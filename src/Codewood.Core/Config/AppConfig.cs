using System.Text.Json;

namespace Codewood.Config;

public record AppConfig(int FieldCount, int RowCount, string[] FieldColors, string[] AnswerColors)
{
    public static AppConfig Load() => Parse(File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "appsettings.json")));

    // Strict also rejects missing, misspelled and null settings.
    public static AppConfig Parse(string json) => JsonSerializer.Deserialize<AppConfig>(json, JsonSerializerOptions.Strict)!;
}
