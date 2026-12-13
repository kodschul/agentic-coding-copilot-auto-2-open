import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.List;
import org.junit.jupiter.api.Test;

class TaskRulesTest {

    static final String EMPTY = "Der Titel darf nicht leer sein.";
    static final String TOO_LONG = "Der Titel darf höchstens 100 Zeichen lang sein.";
    static final String PRIORITY = "Die Priorität muss niedrig, mittel oder hoch sein.";

    @Test
    void gueltigeAufgabeHatKeineFehler() {
        assertEquals(List.of(), TaskRules.validate("Bericht schreiben", "high"));
    }

    @Test
    void leererTitelIstUngueltig() {
        assertEquals(List.of(EMPTY), TaskRules.validate("   ", "low"));
    }

    @Test
    void fehlenderTitelIstUngueltig() {
        assertEquals(List.of(EMPTY), TaskRules.validate(null, "low"));
    }

    @Test
    void titelMit100ZeichenIstErlaubt() {
        assertEquals(List.of(), TaskRules.validate("x".repeat(100), "low"));
    }

    @Test
    void titelMit101ZeichenIstZuLang() {
        assertEquals(List.of(TOO_LONG), TaskRules.validate("x".repeat(101), "low"));
    }

    @Test
    void unbekanntePrioritaetIstUngueltig() {
        assertEquals(List.of(PRIORITY), TaskRules.validate("Test", "dringend"));
    }

    @Test
    void fehlendePrioritaetIstUngueltig() {
        assertEquals(List.of(PRIORITY), TaskRules.validate("Test", null));
    }
}
