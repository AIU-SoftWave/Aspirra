using Aspirra.GoalPlannerService.Contracts;
using Aspirra.GoalPlannerService.Interfaces;
using Aspirra.GoalPlannerService.Models;
using Moq;

namespace Aspirra.GoalPlannerService.Tests;

public class GeneratePlanMoqTests
{
    private const string DraftId = "draft-101";
    private const string StudentId = "student-1";
    private const string GoalId = "goal-101";
    private const string GoalText = "Prepare for CSE454 final exam";

    private static AiPlan ValidAiPlan() =>
        new()
        {
            Milestones = new List<AiMilestone>
            {
                new()
                {
                    Title = "Review Architecture & UML",
                    Deadline = new DateOnly(2026, 12, 10),
                    Tasks = new List<AiTask>
                    {
                        new()
                        {
                            Title = "Practice sequence and state diagrams",
                            DurationHours = 3,
                            Deadline = new DateOnly(2026, 12, 8)
                        }
                    }
                }
            }
        };

    private static PlanDraft SampleDraft(PlanStatus status) =>
        new()
        {
            DraftId = DraftId,
            StudentId = StudentId,
            GoalId = GoalId,
            GoalText = GoalText,
            Status = status,
            CreatedAt = new DateTime(2026, 11, 28, 10, 0, 0, DateTimeKind.Utc),
            UpdatedAt = new DateTime(2026, 11, 28, 10, 0, 0, DateTimeKind.Utc),
            Milestones = new List<Milestone>
            {
                new()
                {
                    MilestoneId = "milestone-1",
                    DraftId = DraftId,
                    Title = "Review Architecture & UML",
                    Deadline = new DateOnly(2026, 12, 10),
                    OrderIndex = 0,
                    Tasks = new List<PlanTask>
                    {
                        new()
                        {
                            TaskId = "task-1",
                            MilestoneId = "milestone-1",
                            Title = "Practice sequence and state diagrams",
                            DurationHours = 3,
                            Deadline = new DateOnly(2026, 12, 8),
                            OrderIndex = 0
                        }
                    }
                }
            }
        };

    private static PlanDraftInput ValidDraftInput() =>
        new()
        {
            GoalId = GoalId,
            GoalText = "Prepare for CSE454 final exam (revised)",
            Milestones = new List<MilestoneInput>
            {
                new()
                {
                    Title = "Review Architecture & SOLID",
                    Deadline = new DateOnly(2026, 12, 12),
                    OrderIndex = 0,
                    Tasks = new List<PlanTaskInput>
                    {
                        new()
                        {
                            Title = "Practice UML and Moq verification",
                            DurationHours = 4,
                            Deadline = new DateOnly(2026, 12, 9),
                            OrderIndex = 0
                        }
                    }
                }
            }
        };

    [Fact]
    public async Task TC_05_2_01_GeneratePlan_WithValidAiPlan_CreatesDraftAndSavesOnce()
    {
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        aiProvider
            .Setup(a => a.GenerateAsync(GoalText))
            .ReturnsAsync(ValidAiPlan());
        repository
            .Setup(r => r.AddAsync(It.IsAny<PlanDraft>()))
            .Returns(Task.CompletedTask);
        repository
            .Setup(r => r.SaveChangesAsync())
            .Returns(Task.CompletedTask);

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.GeneratePlanAsync(new GeneratePlanRequest
        {
            StudentId = StudentId,
            GoalId = GoalId,
            GoalText = GoalText
        });

        Assert.True(result.IsSuccess);
        var draft = result.Value!;
        Assert.Equal(PlanStatus.Draft, draft.Status);
        Assert.Equal(StudentId, draft.StudentId);
        Assert.Equal(GoalId, draft.GoalId);
        Assert.Single(draft.Milestones);
        Assert.Equal("Review Architecture & UML", draft.Milestones[0].Title);
        Assert.Single(draft.Milestones[0].Tasks);
        Assert.Equal(3, draft.Milestones[0].Tasks[0].DurationHours);

        aiProvider.Verify(a => a.GenerateAsync(GoalText), Times.Once);
        repository.Verify(r => r.AddAsync(It.Is<PlanDraft>(d => d.Status == PlanStatus.Draft && d.GoalId == GoalId)), Times.Once);
        repository.Verify(r => r.SaveChangesAsync(), Times.Once);
    }

    [Fact]
    public async Task TC_05_2_02_GeneratePlan_WhenAiThrows_ReturnsAiUnavailableAndDoesNotPersist()
    {
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        aiProvider
            .Setup(a => a.GenerateAsync(GoalText))
            .ThrowsAsync(new HttpRequestException("AI provider unreachable"));

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.GeneratePlanAsync(new GeneratePlanRequest
        {
            StudentId = StudentId,
            GoalId = GoalId,
            GoalText = GoalText
        });

        Assert.False(result.IsSuccess);
        Assert.Equal(503, result.Error!.StatusCode);
        Assert.Equal("AI_UNAVAILABLE", result.Error.Code);

        aiProvider.Verify(a => a.GenerateAsync(GoalText), Times.Once);
        repository.Verify(r => r.AddAsync(It.IsAny<PlanDraft>()), Times.Never);
        repository.Verify(r => r.SaveChangesAsync(), Times.Never);
    }

    [Fact]
    public async Task TC_05_2_03_GeneratePlan_WhenAiReturnsEmptyMilestones_ReturnsAiUnavailableAndDoesNotPersist()
    {
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        aiProvider
            .Setup(a => a.GenerateAsync(GoalText))
            .ReturnsAsync(new AiPlan { Milestones = new List<AiMilestone>() });

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.GeneratePlanAsync(new GeneratePlanRequest
        {
            StudentId = StudentId,
            GoalId = GoalId,
            GoalText = GoalText
        });

        Assert.False(result.IsSuccess);
        Assert.Equal(503, result.Error!.StatusCode);
        Assert.Equal("AI_UNAVAILABLE", result.Error.Code);

        aiProvider.Verify(a => a.GenerateAsync(GoalText), Times.Once);
        repository.Verify(r => r.AddAsync(It.IsAny<PlanDraft>()), Times.Never);
        repository.Verify(r => r.SaveChangesAsync(), Times.Never);
    }

    [Fact]
    public async Task TC_05_2_04_GeneratePlan_WhenMilestoneTitleIsBlank_ReturnsPlanInvalidAndDoesNotPersist()
    {
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        aiProvider
            .Setup(a => a.GenerateAsync(GoalText))
            .ReturnsAsync(new AiPlan
            {
                Milestones = new List<AiMilestone>
                {
                    new()
                    {
                        Title = "   ",
                        Deadline = new DateOnly(2026, 12, 10),
                        Tasks = new List<AiTask>
                        {
                            new() { Title = "Task 1", DurationHours = 2, Deadline = new DateOnly(2026, 12, 8) }
                        }
                    }
                }
            });

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.GeneratePlanAsync(new GeneratePlanRequest
        {
            StudentId = StudentId,
            GoalId = GoalId,
            GoalText = GoalText
        });

        Assert.False(result.IsSuccess);
        Assert.Equal(400, result.Error!.StatusCode);
        Assert.Equal("PLAN_INVALID", result.Error.Code);

        aiProvider.Verify(a => a.GenerateAsync(GoalText), Times.Once);
        repository.Verify(r => r.AddAsync(It.IsAny<PlanDraft>()), Times.Never);
        repository.Verify(r => r.SaveChangesAsync(), Times.Never);
    }

    [Fact]
    public async Task TC_05_2_05_GeneratePlan_WhenTaskDurationNonPositive_ReturnsPlanInvalidAndDoesNotPersist()
    {
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        aiProvider
            .Setup(a => a.GenerateAsync(GoalText))
            .ReturnsAsync(new AiPlan
            {
                Milestones = new List<AiMilestone>
                {
                    new()
                    {
                        Title = "Review Architecture & UML",
                        Deadline = new DateOnly(2026, 12, 10),
                        Tasks = new List<AiTask>
                        {
                            new() { Title = "Invalid duration task", DurationHours = 0, Deadline = new DateOnly(2026, 12, 8) }
                        }
                    }
                }
            });

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.GeneratePlanAsync(new GeneratePlanRequest
        {
            StudentId = StudentId,
            GoalId = GoalId,
            GoalText = GoalText
        });

        Assert.False(result.IsSuccess);
        Assert.Equal(400, result.Error!.StatusCode);
        Assert.Equal("PLAN_INVALID", result.Error.Code);

        aiProvider.Verify(a => a.GenerateAsync(GoalText), Times.Once);
        repository.Verify(r => r.AddAsync(It.IsAny<PlanDraft>()), Times.Never);
        repository.Verify(r => r.SaveChangesAsync(), Times.Never);
    }

    [Fact]
    public async Task TC_05_6_01_Approve_DraftWithValidGoal_TransitionsToApprovedAndSavesOnce()
    {
        var draft = SampleDraft(PlanStatus.Draft);
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        repository
            .Setup(r => r.GetByIdAsync(DraftId))
            .ReturnsAsync(draft);
        goalClient
            .Setup(g => g.GoalExistsAsync(GoalId))
            .ReturnsAsync(true);
        repository
            .Setup(r => r.SaveChangesAsync())
            .Returns(Task.CompletedTask);

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.ApproveAsync(DraftId);

        Assert.True(result.IsSuccess);
        Assert.Equal(PlanStatus.Approved, result.Value!.Status);

        repository.Verify(r => r.GetByIdAsync(DraftId), Times.Once);
        goalClient.Verify(g => g.GoalExistsAsync(GoalId), Times.Once);
        repository.Verify(r => r.SaveChangesAsync(), Times.Once);
    }

    [Fact]
    public async Task TC_05_6_02_Approve_WhenAlreadyApproved_IsIdempotentWithoutExternalOrSaveCalls()
    {
        var draft = SampleDraft(PlanStatus.Approved);
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        repository
            .Setup(r => r.GetByIdAsync(DraftId))
            .ReturnsAsync(draft);

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.ApproveAsync(DraftId);

        Assert.True(result.IsSuccess);
        Assert.Equal(PlanStatus.Approved, result.Value!.Status);

        repository.Verify(r => r.GetByIdAsync(DraftId), Times.Once);
        goalClient.Verify(g => g.GoalExistsAsync(It.IsAny<string>()), Times.Never);
        repository.Verify(r => r.SaveChangesAsync(), Times.Never);
    }

    [Fact]
    public async Task TC_05_5_01_UpdateDraft_WhenApproved_ReturnsPlanNotEditableAndDoesNotSave()
    {
        var draft = SampleDraft(PlanStatus.Approved);
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        repository
            .Setup(r => r.GetByIdAsync(DraftId))
            .ReturnsAsync(draft);

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.UpdateDraftAsync(DraftId, ValidDraftInput());

        Assert.False(result.IsSuccess);
        Assert.Equal(409, result.Error!.StatusCode);
        Assert.Equal("PLAN_NOT_EDITABLE", result.Error.Code);

        repository.Verify(r => r.GetByIdAsync(DraftId), Times.Once);
        repository.Verify(r => r.SaveChangesAsync(), Times.Never);
    }

    [Fact]
    public async Task TC_05_4_01_UpdateDraft_WhenDraft_UpdatesMilestonesAndSavesOnce()
    {
        var draft = SampleDraft(PlanStatus.Draft);
        var repository = new Mock<IPlanDraftRepository>(MockBehavior.Strict);
        var aiProvider = new Mock<IAIProvider>(MockBehavior.Strict);
        var goalClient = new Mock<IGoalClient>(MockBehavior.Strict);

        repository
            .Setup(r => r.GetByIdAsync(DraftId))
            .ReturnsAsync(draft);
        repository
            .Setup(r => r.SaveChangesAsync())
            .Returns(Task.CompletedTask);

        var service = new Services.GoalPlannerService(repository.Object, aiProvider.Object, goalClient.Object);
        var result = await service.UpdateDraftAsync(DraftId, ValidDraftInput());

        Assert.True(result.IsSuccess);
        var updated = result.Value!;
        Assert.Equal(PlanStatus.Draft, updated.Status);
        Assert.Equal("Prepare for CSE454 final exam (revised)", updated.GoalText);
        Assert.Single(updated.Milestones);
        Assert.Equal("Review Architecture & SOLID", updated.Milestones[0].Title);
        Assert.Single(updated.Milestones[0].Tasks);
        Assert.Equal(4, updated.Milestones[0].Tasks[0].DurationHours);

        repository.Verify(r => r.GetByIdAsync(DraftId), Times.Once);
        repository.Verify(r => r.SaveChangesAsync(), Times.Once);
    }
}
