package io.github.consterna.modpackes;

import net.minecraft.network.chat.Component;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * El wrapper que conecta Fabric API con {@link Reescritor}/{@link Tabla}: no depende de un juego corriendo, así
 * que se prueba llamando directo a sus métodos (ver la nota de visibilidad en {@link ModpackESRuntime}).
 */
class ModpackESRuntimeTest {
    @AfterEach
    void limpiarEstadoEstatico() {
        ModpackESRuntime.tabla = Tabla.VACIA;
        ModpackESRuntime.avisado = false;
    }

    private static Tabla tabla(String ingles, String espanol) {
        Map<String, String> mapa = new HashMap<>();
        mapa.put(ingles, espanol);
        return new Tabla(mapa);
    }

    @Test
    void variantesSoloCuandoElJuegoEstaEnEspanol() {
        assertEquals(List.of(), ModpackESRuntime.variantes(null));
        assertEquals(List.of(), ModpackESRuntime.variantes("en_us"));
        assertEquals(List.of("es_mx", "es_es"), ModpackESRuntime.variantes("es_mx"));
        assertEquals(List.of("es_ar", "es_mx", "es_es"), ModpackESRuntime.variantes("es_ar"));
    }

    @Test
    void alRecibirMensajeTraduceElTextoDeLaTabla() {
        ModpackESRuntime.tabla = tabla("TPA request expired!", "¡La solicitud de TPA expiró!");
        Component resultado = ModpackESRuntime.alRecibirMensaje(Component.literal("TPA request expired!"), false);
        assertEquals("¡La solicitud de TPA expiró!", resultado.getString());
    }

    @Test
    void alRecibirMensajeDejaIgualLoQueNoEstaEnLaTabla() {
        ModpackESRuntime.tabla = tabla("Hello", "Hola");
        Component original = Component.literal("Goodbye");
        assertSame(original, ModpackESRuntime.alRecibirMensaje(original, false));
    }

    @Test
    void alCrearTooltipTraduceCadaLineaPorSeparado() {
        ModpackESRuntime.tabla = tabla("Iron Ingot", "Lingote de hierro");
        List<Component> lineas = new ArrayList<>(List.of(Component.literal("Iron Ingot"), Component.literal("Rare")));
        ModpackESRuntime.alCrearTooltip(lineas);
        assertEquals("Lingote de hierro", lineas.get(0).getString());
        assertEquals("Rare", lineas.get(1).getString()); // sin traducción: queda igual
    }

    @Test
    void unFalloInesperadoSeAnotaUnaSolaVezYNuncaRompeElJuego() {
        // Esto no debería pasar nunca (Reescritor/Tabla no lanzan), pero el wrapper promete no romper el juego
        // pase lo que pase: lo probamos forzando un estado corrupto a propósito.
        ModpackESRuntime.tabla = null;
        Component original = Component.literal("cualquier cosa");
        assertDoesNotThrow(() -> {
            assertSame(original, ModpackESRuntime.alRecibirMensaje(original, false));
            assertSame(original, ModpackESRuntime.alRecibirMensaje(original, false)); // y una segunda vez tampoco
        });
        assertTrue(ModpackESRuntime.avisado);
    }
}
