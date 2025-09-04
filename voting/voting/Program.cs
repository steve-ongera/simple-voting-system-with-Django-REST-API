using System;
using System.Net.Http;
using System.Text;
using System.Threading.Tasks;

class Program
{
    static readonly HttpClient client = new HttpClient();

    static async Task Main(string[] args)
    {
        Console.WriteLine("=== Voting System ===");

        Console.Write("Enter Username (First Name in ID): ");
        string username = Console.ReadLine();

        Console.Write("Enter Password (ID Number): ");
        string password = Console.ReadLine();

        // LOGIN
        var loginData = new StringContent(
            $"{{\"username\":\"{username}\",\"password\":\"{password}\"}}",
            Encoding.UTF8,
            "application/json"
        );

        var loginResponse = await client.PostAsync("http://127.0.0.1:8000/api/login/", loginData);
        string loginResult = await loginResponse.Content.ReadAsStringAsync();

        if (!loginResponse.IsSuccessStatusCode)
        {
            Console.WriteLine("Login failed: " + loginResult);
            return;
        }

        Console.WriteLine("Login Response: " + loginResult);

        if (loginResult.Contains("\"role\":\"admin\""))
        {
            Console.WriteLine("Welcome Admin. You can view results in Django Admin.");
        }
        else if (loginResult.Contains("\"role\":\"voter\""))
        {
            if (loginResult.Contains("\"has_voted\":true"))
            {
                Console.WriteLine("You have already voted!");
            }
            else
            {
                Console.Write("Enter candidate you want to vote for: ");
                string candidate = Console.ReadLine();

                var voteData = new StringContent(
                    $"{{\"username\":\"{username}\",\"candidate\":\"{candidate}\"}}",
                    Encoding.UTF8,
                    "application/json"
                );

                var voteResponse = await client.PostAsync("http://127.0.0.1:8000/api/vote/", voteData);
                string voteResult = await voteResponse.Content.ReadAsStringAsync();
                Console.WriteLine("Vote Response: " + voteResult);
            }
        }
    }
}
