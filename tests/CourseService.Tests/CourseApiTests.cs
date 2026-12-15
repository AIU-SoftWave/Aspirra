using System.Net;
using Aspirra.CourseService.Data;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Xunit;

namespace Aspirra.CourseService.Tests;

public class CourseApiTests
{
    private sealed class CourseApiFactory : WebApplicationFactory<Program>
    {
        private readonly string _databaseName = $"aspirra-course-api-{Guid.NewGuid():N}";

        protected override void ConfigureWebHost(IWebHostBuilder builder)
        {
            builder.UseEnvironment("Testing");
            builder.ConfigureServices(services =>
            {
                var registrations = services
                    .Where(d =>
                        d.ServiceType == typeof(DbContextOptions) ||
                        d.ServiceType == typeof(DbContextOptions<CourseDbContext>) ||
                        (d.ServiceType.IsGenericType &&
                         d.ServiceType.GetGenericArguments().Contains(typeof(CourseDbContext))))
                    .ToList();

                foreach (var registration in registrations)
                {
                    services.Remove(registration);
                }

                services.AddDbContext<CourseDbContext>(options =>
                    options.UseInMemoryDatabase(_databaseName));
            });
        }
    }

    [Fact]
    public async Task HealthEndpoint_ReturnsOkHealthy()
    {
        await using var factory = new CourseApiFactory();
        using var client = factory.CreateClient();

        var response = await client.GetAsync("/health");

        Assert.Equal(HttpStatusCode.OK, response.StatusCode);
    }
}
