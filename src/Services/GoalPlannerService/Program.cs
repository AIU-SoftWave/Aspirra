using System.Text.Json.Serialization;
using Aspirra.GoalPlannerService.Clients;
using Aspirra.GoalPlannerService.Data;
using Aspirra.GoalPlannerService.Interfaces;
using Aspirra.GoalPlannerService.Repositories;
using Aspirra.GoalPlannerService.Services;
using Microsoft.EntityFrameworkCore;
using Scalar.AspNetCore;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddOpenApi();
builder.Services
    .AddControllers()
    .AddJsonOptions(options =>
        options.JsonSerializerOptions.Converters.Add(new JsonStringEnumConverter()));

var connectionString = builder.Configuration.GetConnectionString("Default")
    ?? "Host=aspirra-db;Port=5432;Database=aspirra;Username=aspirra_user;Password=aspirra_password";

builder.Services.AddDbContext<GoalPlannerDbContext>(options =>
    options.UseNpgsql(
        connectionString,
        npgsql => npgsql.MigrationsHistoryTable("__EFMigrationsHistory", "goal_planner")));

builder.Services.AddScoped<IPlanDraftRepository, PlanDraftRepository>();
builder.Services.AddScoped<IGoalPlanner, GoalPlannerService>();
builder.Services.AddSingleton<IAIProvider, MockAIProvider>();

var academicService = builder.Configuration["Services:AcademicService"]
    ?? new UriBuilder(Uri.UriSchemeHttp, "academic-service", 8080).Uri.ToString();

builder.Services.AddHttpClient<IGoalClient, HttpGoalClient>(client =>
{
    client.BaseAddress = new Uri(academicService.TrimEnd('/') + "/");
});

var app = builder.Build();

if (app.Environment.IsDevelopment())
{
    app.MapOpenApi();
    app.MapScalarApiReference(options =>
        options.WithTitle("Aspirra Goal Planner Service API"));
}

app.MapControllers();

using (var scope = app.Services.CreateScope())
{
    var dbContext = scope.ServiceProvider.GetRequiredService<GoalPlannerDbContext>();
    const int maxAttempts = 10;

    for (var attempt = 1; ; attempt++)
    {
        try
        {
            if (!dbContext.Database.IsRelational())
            {
                app.Logger.LogInformation("Skipping EF Core migrations for non-relational provider.");
                break;
            }
            await dbContext.Database.MigrateAsync();
            break;
        }
        catch (Exception exception) when (attempt < maxAttempts)
        {
            app.Logger.LogWarning(
                exception,
                "Database initialization attempt {Attempt} of {MaxAttempts} failed. Retrying in 3 seconds.",
                attempt,
                maxAttempts);
            await Task.Delay(TimeSpan.FromSeconds(3));
        }
    }
}

app.Run();

public partial class Program
{
}
