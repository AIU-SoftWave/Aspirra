using System.Net;
using Aspirra.GoalPlannerService.Data;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;

namespace Aspirra.GoalPlannerService.Tests;

public class GoalPlannerApiTests
{
    private sealed class GoalPlannerApiFactory : WebApplicationFactory<Program>
    {
        private readonly string _databaseName = $"aspirra-goal-planner-api-{Guid.NewGuid():N}";

        protected override void ConfigureWebHost(IWebHostBuilder builder)
        {
            builder.UseEnvironment("Testing");
            builder.ConfigureServices(services =>
            {
                var registrations = services
                    .Where(d =>
                        d.ServiceType == typeof(DbContextOptions) ||
                        d.ServiceType == typeof(DbContextOptions<GoalPlannerDbContext>) ||
                        (d.ServiceType.IsGenericType &&
                         d.ServiceType.GetGenericArguments().Contains(typeof(GoalPlannerDbContext))))
                    .ToList();

                foreach (var registration in registrations)
                {
                    services.Remove(registration);
                }

                services.AddDbContext<GoalPlannerDbContext>(options =>
                    options.UseInMemoryDatabase(_databaseName));
            });
        }
    }

    [Fact]
    public async Task HealthEndpoint_ReturnsOkHealthy()
    {
        await using var factory = new GoalPlannerApiFactory();
        using var client = factory.CreateClient();

        var response = await client.GetAsync("/health");

        Assert.Equal(HttpStatusCode.OK, response.StatusCode);
    }
}
