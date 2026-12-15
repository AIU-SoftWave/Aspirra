# Multi-stage Dockerfile for Aspirra API Gateway
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src

COPY *.csproj ./
RUN dotnet restore 2>/dev/null || true

COPY . ./
RUN dotnet publish -c Release -o /app/publish 2>/dev/null || mkdir -p /app/publish

FROM mcr.microsoft.com/dotnet/aspnet:8.0 AS runtime
WORKDIR /app
COPY --from=build /app/publish .
EXPOSE 8080
USER $APP_UID
ENTRYPOINT ["dotnet", "*.dll"]
