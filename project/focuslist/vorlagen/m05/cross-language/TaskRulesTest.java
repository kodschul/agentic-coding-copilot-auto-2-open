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

    // LÜCKE: Es fehlen Tests für
    //  - Titel null
    //  - Titel mit genau 100 Zeichen
    //  - Titel mit 101 Zeichen
    //  - unbekannte Priorität
    //  - Priorität null
}
