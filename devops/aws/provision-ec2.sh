#!/usr/bin/env bash
# Idempotently provision and bootstrap a free-tier AWS EC2 host for Aspirra.
set -euo pipefail

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
    cat <<'EOF'
Usage: ./devops/aws/provision-ec2.sh

Environment overrides:
  AWS_REGION      AWS region (default: us-east-1)
  INSTANCE_NAME   EC2 Name tag (default: aspirra-ec2)
  INSTANCE_TYPE   EC2 instance type (default: t3.micro; e.g., t2.micro)
  AMI_OS          Base OS: al2023 or ubuntu (default: al2023)
  KEY_NAME        EC2 key pair name (default: aspirra-ec2-key)
  KEY_DIR         Local directory for private PEM (default: $HOME/.ssh)
  SG_NAME         Security group name (default: aspirra-ec2-sg)
  SSH_CIDR        CIDR allowed on port 22 (default: 0.0.0.0/0)
EOF
    exit 0
fi

AWS_BIN="${AWS_BIN:-$(command -v aws 2>/dev/null || echo /usr/local/aws-cli/v2/2.44.0/dist/aws)}"
if [[ ! -x "$AWS_BIN" ]]; then
    echo "Error: AWS CLI not found. Install AWS CLI v2 or set AWS_BIN." >&2
    exit 1
fi

AWS_REGION="${AWS_REGION:-us-east-1}"
INSTANCE_NAME="${INSTANCE_NAME:-aspirra-ec2}"
INSTANCE_TYPE="${INSTANCE_TYPE:-t3.micro}"
AMI_OS="${AMI_OS:-al2023}"
KEY_NAME="${KEY_NAME:-aspirra-ec2-key}"
KEY_DIR="${KEY_DIR:-${HOME}/.ssh}"
KEY_FILE="${KEY_DIR}/${KEY_NAME}.pem"
SG_NAME="${SG_NAME:-aspirra-ec2-sg}"
SSH_CIDR="${SSH_CIDR:-0.0.0.0/0}"

if ! "$AWS_BIN" sts get-caller-identity --region "$AWS_REGION" >/dev/null 2>&1; then
    echo "Error: AWS CLI is not authenticated. Run 'aws login' or 'aws configure' first." >&2
    exit 1
fi

case "$AMI_OS" in
    al2023)
        AMI_PARAM="/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64"
        EC2_USER="ec2-user"
        ;;
    ubuntu)
        AMI_PARAM="/aws/service/canonical/ubuntu/server/24.04/stable/current/amd64/hvm/ebs-gp3/ami-id"
        EC2_USER="ubuntu"
        ;;
    *)
        echo "Error: Unsupported AMI_OS '${AMI_OS}'. Use 'al2023' or 'ubuntu'." >&2
        exit 1
        ;;
esac

echo "[1/5] Resolving latest ${AMI_OS} AMI in ${AWS_REGION}..."
AMI_ID="$("$AWS_BIN" ssm get-parameter \
    --region "$AWS_REGION" \
    --name "$AMI_PARAM" \
    --query 'Parameter.Value' \
    --output text)"

echo "[2/5] Ensuring EC2 key pair '${KEY_NAME}'..."
mkdir -p "$KEY_DIR"
chmod 700 "$KEY_DIR"
if ! "$AWS_BIN" ec2 describe-key-pairs --region "$AWS_REGION" --key-names "$KEY_NAME" >/dev/null 2>&1; then
    "$AWS_BIN" ec2 create-key-pair \
        --region "$AWS_REGION" \
        --key-name "$KEY_NAME" \
        --key-type ed25519 \
        --query 'KeyMaterial' \
        --output text > "$KEY_FILE"
    chmod 600 "$KEY_FILE"
    echo "Created key pair and saved private key to ${KEY_FILE}"
else
    echo "Reusing existing key pair '${KEY_NAME}' (expected local key: ${KEY_FILE})"
fi

echo "[3/5] Ensuring security group '${SG_NAME}' (ports 22, 80, 5011-5018)..."
VPC_ID="$("$AWS_BIN" ec2 describe-vpcs \
    --region "$AWS_REGION" \
    --filters "Name=is-default,Values=true" \
    --query 'Vpcs[0].VpcId' \
    --output text)"

if [[ -z "$VPC_ID" || "$VPC_ID" == "None" ]]; then
    echo "Error: No default VPC found in ${AWS_REGION}." >&2
    exit 1
fi

SG_ID="$("$AWS_BIN" ec2 describe-security-groups \
    --region "$AWS_REGION" \
    --filters "Name=vpc-id,Values=${VPC_ID}" "Name=group-name,Values=${SG_NAME}" \
    --query 'SecurityGroups[0].GroupId' \
    --output text)"

if [[ -z "$SG_ID" || "$SG_ID" == "None" ]]; then
    SG_ID="$("$AWS_BIN" ec2 create-security-group \
        --region "$AWS_REGION" \
        --vpc-id "$VPC_ID" \
        --group-name "$SG_NAME" \
        --description "Aspirra EC2 security group (SSH, HTTP, microservices 5011-5018)" \
        --query 'GroupId' \
        --output text)"
fi

ensure_ingress_rule() {
    local from_port="$1"
    local to_port="$2"
    local cidr="$3"
    "$AWS_BIN" ec2 authorize-security-group-ingress \
        --region "$AWS_REGION" \
        --group-id "$SG_ID" \
        --protocol tcp \
        --port "${from_port}-${to_port}" \
        --cidr "$cidr" >/dev/null 2>&1 || true
}

ensure_ingress_rule 22 22 "$SSH_CIDR"
ensure_ingress_rule 80 80 "0.0.0.0/0"
ensure_ingress_rule 5011 5018 "0.0.0.0/0"

echo "[4/5] Checking for existing EC2 instance '${INSTANCE_NAME}'..."
INSTANCE_ID="$("$AWS_BIN" ec2 describe-instances \
    --region "$AWS_REGION" \
    --filters "Name=tag:Name,Values=${INSTANCE_NAME}" "Name=instance-state-name,Values=pending,running,stopping,stopped" \
    --query 'Reservations[0].Instances[0].InstanceId' \
    --output text)"

USER_DATA="$(cat <<EOF
#!/usr/bin/env bash
set -euo pipefail

# Add 2 GiB swap so 8 .NET services and PostgreSQL fit comfortably on 1 GiB free-tier hosts.
if [ ! -f /swapfile ]; then
    fallocate -l 2G /swapfile || dd if=/dev/zero of=/swapfile bs=1M count=2048
    chmod 600 /swapfile
    mkswap /swapfile
    swapon /swapfile
    echo '/swapfile swap swap defaults 0 0' >> /etc/fstab
fi

if command -v dnf >/dev/null 2>&1; then
    dnf update -y
    dnf install -y docker curl
    systemctl enable --now docker
    mkdir -p /usr/local/lib/docker/cli-plugins
    COMPOSE_VERSION="v2.32.4"
    curl -fsSL --proto '=https' --tlsv1.2 \
        "https://github.com/docker/compose/releases/download/\${COMPOSE_VERSION}/docker-compose-linux-x86_64" \
        -o /usr/local/lib/docker/cli-plugins/docker-compose
    chmod +x /usr/local/lib/docker/cli-plugins/docker-compose
elif command -v apt-get >/dev/null 2>&1; then
    apt-get update -y
    apt-get install -y ca-certificates curl gnupg
    install -m 0755 -d /etc/apt/keyrings
    curl -fsSL --proto '=https' --tlsv1.2 https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
    chmod a+r /etc/apt/keyrings/docker.asc
    . /etc/os-release
    echo "deb [arch=\$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \${VERSION_CODENAME} stable" \
        > /etc/apt/sources.list.d/docker.list
    apt-get update -y
    apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
    systemctl enable --now docker
fi

usermod -aG docker "${EC2_USER}"
mkdir -p "/home/${EC2_USER}/aspirra"
chown -R "${EC2_USER}:${EC2_USER}" "/home/${EC2_USER}/aspirra"
EOF
)"

if [[ -z "$INSTANCE_ID" || "$INSTANCE_ID" == "None" ]]; then
    echo "Launching new ${INSTANCE_TYPE} instance (${AMI_ID})..."
    INSTANCE_ID="$("$AWS_BIN" ec2 run-instances \
        --region "$AWS_REGION" \
        --image-id "$AMI_ID" \
        --instance-type "$INSTANCE_TYPE" \
        --key-name "$KEY_NAME" \
        --security-group-ids "$SG_ID" \
        --user-data "$USER_DATA" \
        --block-device-mappings '[{"DeviceName":"/dev/xvda","Ebs":{"VolumeSize":20,"VolumeType":"gp3"}}]' \
        --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=${INSTANCE_NAME}},{Key=Project,Value=Aspirra}]" \
        --query 'Instances[0].InstanceId' \
        --output text)"
else
    STATE="$("$AWS_BIN" ec2 describe-instances \
        --region "$AWS_REGION" \
        --instance-ids "$INSTANCE_ID" \
        --query 'Reservations[0].Instances[0].State.Name' \
        --output text)"
    echo "Found existing instance ${INSTANCE_ID} (state: ${STATE})"
    if [[ "$STATE" == "stopped" ]]; then
        "$AWS_BIN" ec2 start-instances --region "$AWS_REGION" --instance-ids "$INSTANCE_ID" >/dev/null
    fi
fi

echo "[5/5] Waiting for instance ${INSTANCE_ID} to reach running state..."
"$AWS_BIN" ec2 wait instance-running --region "$AWS_REGION" --instance-ids "$INSTANCE_ID"

PUBLIC_IP="$("$AWS_BIN" ec2 describe-instances \
    --region "$AWS_REGION" \
    --instance-ids "$INSTANCE_ID" \
    --query 'Reservations[0].Instances[0].PublicIpAddress' \
    --output text)"

cat <<EOF

Provisioning complete.
  Instance ID : ${INSTANCE_ID}
  Public IP   : ${PUBLIC_IP}
  SSH User    : ${EC2_USER}
  Key File    : ${KEY_FILE}
  Security Grp: ${SG_ID} (ports 22, 80, 5011-5018)

Configure GitHub Environment 'production' (Settings -> Environments -> production):
  1. Enable 'Required reviewers' and add at least one reviewer for manual approval.
  2. Add Environment (or Repository) Secrets:
       EC2_HOST    = ${PUBLIC_IP}
       EC2_USER    = ${EC2_USER}
       EC2_SSH_KEY = <contents of ${KEY_FILE}>

Configure Jenkins Global Credentials (optional, for Jenkinsfile):
  ec2-host    (Secret text) = ${PUBLIC_IP}
  ec2-user    (Secret text) = ${EC2_USER}
  ec2-ssh-key (Secret text) = <contents of ${KEY_FILE}>
EOF
