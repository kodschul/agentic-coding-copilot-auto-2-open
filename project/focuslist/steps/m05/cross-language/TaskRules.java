import java.util.ArrayList;
import java.util.List;
import java.util.Set;

/** Regeln für Aufgaben, übertragen aus TaskRules.cs. */
public final class TaskRules {

    public static final int MAX_TITLE = 100;
    private static final Set<String> PRIORITIES = Set.of("low", "medium", "high");

    private TaskRules() {
    }

    /** Liefert alle Regelverstöße, leere Liste = gültig. */
    public static List<String> validate(String title, String priority) {
        List<String> errors = new ArrayList<>();
        String cleaned = title == null ? "" : title.strip();

        if (cleaned.isEmpty()) {
            errors.add("Der Titel darf nicht leer sein.");
        } else if (cleaned.length() > MAX_TITLE) {
            errors.add("Der Titel darf höchstens " + MAX_TITLE + " Zeichen lang sein.");
        }

        // Set.of(...).contains(null) wirft eine NullPointerException, daher zuerst prüfen
        if (priority == null || !PRIORITIES.contains(priority)) {
            errors.add("Die Priorität muss niedrig, mittel oder hoch sein.");
        }
        return errors;
    }
}
