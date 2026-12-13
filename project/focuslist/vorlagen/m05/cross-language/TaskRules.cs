using System;
using System.Collections.Generic;

namespace FocusList
{
    /// <summary>Regeln für Aufgaben aus dem bisherigen .NET-Dienst.</summary>
    public static class TaskRules
    {
        public const int MaxTitle = 100;
        private static readonly string[] Priorities = { "low", "medium", "high" };

        /// <summary>Liefert alle Regelverstöße, leere Liste = gültig.</summary>
        public static List<string> Validate(string? title, string? priority)
        {
            var errors = new List<string>();
            var cleaned = (title ?? "").Trim();

            if (cleaned.Length == 0)
                errors.Add("Der Titel darf nicht leer sein.");
            else if (cleaned.Length > MaxTitle)
                errors.Add($"Der Titel darf höchstens {MaxTitle} Zeichen lang sein.");

            if (priority is null || Array.IndexOf(Priorities, priority) < 0)
                errors.Add("Die Priorität muss niedrig, mittel oder hoch sein.");

            return errors;
        }
    }
}
