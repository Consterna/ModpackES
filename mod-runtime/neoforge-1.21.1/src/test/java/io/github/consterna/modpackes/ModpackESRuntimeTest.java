package io.github.consterna.modpackes;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;

import java.lang.reflect.Field;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * Los manejadores de eventos de NeoForge ({@code ClientChatReceivedEvent}, {@code ItemTooltipEvent}…) no se
 * arman fácil sin un juego corriendo, así que esto prueba directo (con reflexión, sin cambiar la visibilidad de
 * {@link ModpackESRuntime}) lo que sí es independiente del juego: a qué variantes de idioma busca la tabla, y
 * que un fallo inesperado se anota una sola vez sin romper nada (la misma garantía que usan los cinco
 * manejadores, probada una vez en vez de simular cada evento).
 */
class ModpackESRuntimeTest {
    @AfterEach
    void limpiarEstadoEstatico() throws ReflectiveOperationException {
        campo("avisado").set(null, false);
    }

    private static Field campo(String nombre) throws ReflectiveOperationException {
        Field campo = ModpackESRuntime.class.getDeclaredField(nombre);
        campo.setAccessible(true);
        return campo;
    }

    @Test
    void variantesSoloCuandoElJuegoEstaEnEspanol() {
        assertEquals(List.of(), ModpackESRuntime.variantes(null));
        assertEquals(List.of(), ModpackESRuntime.variantes("en_us"));
        assertEquals(List.of("es_mx", "es_es"), ModpackESRuntime.variantes("es_mx"));
        assertEquals(List.of("es_ar", "es_mx", "es_es"), ModpackESRuntime.variantes("es_ar"));
    }

    @Test
    void unFalloSeAnotaUnaSolaVez() throws ReflectiveOperationException {
        var avisar = ModpackESRuntime.class.getDeclaredMethod("avisar", Throwable.class);
        avisar.setAccessible(true);
        Field avisado = campo("avisado");

        assertFalse((Boolean) avisado.get(null));
        avisar.invoke(null, new RuntimeException("primero"));
        assertTrue((Boolean) avisado.get(null));
        avisar.invoke(null, new RuntimeException("segundo")); // no debe lanzar ni volver a anotarlo
        assertTrue((Boolean) avisado.get(null));
    }
}
