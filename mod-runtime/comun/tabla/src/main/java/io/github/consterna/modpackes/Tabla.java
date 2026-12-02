package io.github.consterna.modpackes;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParseException;
import com.google.gson.JsonParser;

import java.io.IOException;
import java.io.Reader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Tabla de textos «inglés → español» que genera ModpackES. Hay dos clases de entrada:
 * <ul>
 *   <li><b>Exactas</b>: solo coinciden si el texto es idéntico (salvo los espacios de los bordes, que se conservan).</li>
 *   <li><b>Plantillas</b>: la clave lleva {@code %s} o {@code %d} (como el {@code String.format} del mod original) y coinciden
 *       con cualquier texto que sea ese mismo molde con otros datos: «Hello %s!» coincide con «Hello Steve!». El español
 *       reutiliza lo capturado; puede llevar {@code %1$s}, {@code %2$s} para cambiar el orden.</li>
 * </ul>
 * No hay traducción aproximada ni en vivo.
 */
public final class Tabla {
    public static final Tabla VACIA = new Tabla(Collections.<String, String>emptyMap());

    private static final Pattern MARCADOR = Pattern.compile("%(?:(\\d+)\\$)?([sd%])");
    private static final int MINIMO_FIJO = 4; // una plantilla con casi nada de texto fijo coincidiría con cualquier cosa
    private static final int TAMANO_CACHE = 512;
    private static final String SIN_COINCIDENCIA = "\u0000";

    private final Map<String, String> exactos;
    private final List<Plantilla> plantillas;
    private final Map<String, String> cache = new LinkedHashMap<String, String>(64, 0.75f, true) {
        @Override
        protected boolean removeEldestEntry(Map.Entry<String, String> eldest) {
            return size() > TAMANO_CACHE;
        }
    };

    public Tabla(Map<String, String> textos) {
        Map<String, String> exactos = new HashMap<>();
        List<Plantilla> plantillas = new ArrayList<>();
        for (Map.Entry<String, String> e : textos.entrySet()) {
            if (esPlantilla(e.getKey())) {
                Plantilla p = Plantilla.crear(e.getKey(), e.getValue());
                if (p != null) {
                    plantillas.add(p);
                }
            } else {
                exactos.put(e.getKey(), e.getValue());
            }
        }
        plantillas.sort(Comparator.comparingInt((Plantilla p) -> p.fijo.length()).reversed()); // la más específica primero
        this.exactos = Collections.unmodifiableMap(exactos);
        this.plantillas = Collections.unmodifiableList(plantillas);
    }

    /** Lee un objeto JSON {"inglés": "español"}. Lo que no sea texto se ignora. */
    public static Tabla leer(Reader lector) throws IOException {
        JsonElement raiz;
        try {
            raiz = new JsonParser().parse(lector); // el único que existe también en el Gson de 1.16.5
        } catch (JsonParseException e) {
            throw new IOException("La tabla de textos no es JSON válido", e);
        }
        if (!raiz.isJsonObject()) {
            throw new IOException("La tabla de textos no es un objeto JSON");
        }
        JsonObject objeto = raiz.getAsJsonObject();
        Map<String, String> mapa = new HashMap<>();
        for (Map.Entry<String, JsonElement> e : objeto.entrySet()) {
            JsonElement v = e.getValue();
            if (v.isJsonPrimitive() && v.getAsJsonPrimitive().isString() && !v.getAsString().isEmpty()) {
                mapa.put(e.getKey(), v.getAsString());
            }
        }
        return new Tabla(mapa);
    }

    /** Une dos tablas; si un texto está en las dos, manda la de {@code otra}. */
    public Tabla combinar(Tabla otra) {
        if (otra.vacia()) {
            return this;
        }
        Map<String, String> mapa = new HashMap<>(this.comoMapa());
        mapa.putAll(otra.comoMapa());
        return new Tabla(mapa);
    }

    private Map<String, String> comoMapa() {
        Map<String, String> mapa = new HashMap<>(exactos);
        for (Plantilla p : plantillas) {
            mapa.put(p.clave, p.valor);
        }
        return mapa;
    }

    public boolean vacia() {
        return exactos.isEmpty() && plantillas.isEmpty();
    }

    public int tamano() {
        return exactos.size() + plantillas.size();
    }

    public int plantillas() {
        return plantillas.size();
    }

    /** La traducción de {@code texto}, o {@code null} si no está en la tabla o no cambia nada. */
    public String traducir(String texto) {
        if (texto == null || texto.isEmpty() || vacia()) {
            return null;
        }
        String directo = buscar(texto);
        if (directo != null) {
            return directo.equals(texto) ? null : directo;
        }
        String nucleo = sinBordes(texto);
        if (nucleo.isEmpty() || nucleo.length() == texto.length()) {
            return null;
        }
        String traduccion = buscar(nucleo);
        if (traduccion == null || traduccion.equals(nucleo)) {
            return null;
        }
        int inicio = espaciosAlInicio(texto);
        int fin = espaciosAlFinal(texto);
        return texto.substring(0, inicio) + traduccion + texto.substring(texto.length() - fin);
    }

    // Como String.strip(), String.stripLeading() y String.stripTrailing() de Java 11, que Java 8 no tiene
    private static int espaciosAlInicio(String texto) {
        int i = 0;
        while (i < texto.length() && Character.isWhitespace(texto.charAt(i))) {
            i++;
        }
        return i;
    }

    private static int espaciosAlFinal(String texto) {
        int i = 0;
        while (i < texto.length() && Character.isWhitespace(texto.charAt(texto.length() - 1 - i))) {
            i++;
        }
        return i;
    }

    private static String sinBordes(String texto) {
        int inicio = espaciosAlInicio(texto);
        return inicio == texto.length() ? "" : texto.substring(inicio, texto.length() - espaciosAlFinal(texto));
    }

    private String buscar(String texto) {
        String exacto = exactos.get(texto);
        if (exacto != null) {
            return exacto;
        }
        if (plantillas.isEmpty()) {
            return null;
        }
        synchronized (cache) { // los tooltips piden el mismo texto cada cuadro: se recuerda el resultado
            String guardado = cache.get(texto);
            if (guardado != null) {
                return guardado.equals(SIN_COINCIDENCIA) ? null : guardado;
            }
            String resultado = null;
            for (Plantilla p : plantillas) {
                resultado = p.aplicar(texto);
                if (resultado != null) {
                    break;
                }
            }
            cache.put(texto, resultado == null ? SIN_COINCIDENCIA : resultado);
            return resultado;
        }
    }

    private static boolean esPlantilla(String clave) {
        Matcher m = MARCADOR.matcher(clave);
        while (m.find()) {
            if (!m.group(2).equals("%")) {
                return true;
            }
        }
        return false;
    }

    /** Un molde con datos variables: «Hello %s!» → «¡Hola %s!». */
    private static final class Plantilla {
        final String clave;
        final String valor;
        final String fijo; // el texto de la clave sin los marcadores
        final String[] tramos; // el texto fijo entre marcadores: uno más que grupos (el primero puede ser "")
        final boolean[] esNumero; // por grupo: %d (un entero, con signo opcional) o %s (cualquier texto no vacío)
        final List<Object> destino; // trozos de texto y números de grupo (Integer, desde 1)

        private Plantilla(String clave, String valor, String fijo, String[] tramos, boolean[] esNumero,
                List<Object> destino) {
            this.clave = clave;
            this.valor = valor;
            this.fijo = fijo;
            this.tramos = tramos;
            this.esNumero = esNumero;
            this.destino = destino;
        }

        /** {@code null} si la plantilla no es segura (poco texto fijo o marcadores que no cuadran). */
        static Plantilla crear(String clave, String valor) {
            // Separa la clave en los tramos de texto fijo entre marcadores (uno más que marcadores) y qué tipo es
            // cada marcador (%s o %d). Ver `capturar` para cómo se usan.
            List<String> segmentos = new ArrayList<>();
            List<Integer> argumentos = new ArrayList<>(); // qué argumento llena cada grupo (ver `destino`)
            List<Boolean> esDigito = new ArrayList<>();
            StringBuilder fijo = new StringBuilder();
            StringBuilder segmentoActual = new StringBuilder();
            int ultimo = 0;
            int siguiente = 1;
            Matcher m = MARCADOR.matcher(clave);
            while (m.find()) {
                String tramo = clave.substring(ultimo, m.start());
                segmentoActual.append(tramo);
                fijo.append(tramo);
                if (m.group(2).equals("%")) {
                    segmentoActual.append('%');
                    fijo.append('%');
                } else {
                    segmentos.add(segmentoActual.toString());
                    segmentoActual = new StringBuilder();
                    argumentos.add(m.group(1) != null ? Integer.parseInt(m.group(1)) : siguiente++);
                    esDigito.add(m.group(2).equals("d"));
                }
                ultimo = m.end();
            }
            String cola = clave.substring(ultimo);
            segmentoActual.append(cola);
            fijo.append(cola);
            segmentos.add(segmentoActual.toString());

            int grupos = argumentos.size();
            if (grupos == 0 || sinBordes(fijo.toString()).length() < MINIMO_FIJO) {
                return null;
            }
            List<Object> destino = destino(valor, argumentos);
            if (destino == null) {
                return null;
            }

            boolean[] numeros = new boolean[grupos];
            for (int i = 0; i < grupos; i++) {
                numeros[i] = esDigito.get(i);
            }
            return new Plantilla(clave, valor, fijo.toString(), segmentos.toArray(new String[0]), numeros, destino);
        }

        /** Trozos del español; cada dato apunta al grupo de la clave que llenó ese mismo argumento. */
        private static List<Object> destino(String valor, List<Integer> argumentos) {
            int grupos = argumentos.size();
            List<Object> partes = new ArrayList<>();
            Matcher m = MARCADOR.matcher(valor);
            int ultimo = 0;
            int siguiente = 1;
            boolean[] usado = new boolean[grupos + 1];
            while (m.find()) {
                if (m.start() > ultimo) {
                    partes.add(valor.substring(ultimo, m.start()));
                }
                if (m.group(2).equals("%")) {
                    partes.add("%");
                } else {
                    int argumento = m.group(1) != null ? Integer.parseInt(m.group(1)) : siguiente++;
                    int grupo = argumentos.indexOf(argumento) + 1;
                    if (grupo == 0) {
                        return null; // el español pide un dato que el inglés no tiene
                    }
                    usado[grupo] = true;
                    partes.add(grupo);
                }
                ultimo = m.end();
            }
            if (ultimo < valor.length()) {
                partes.add(valor.substring(ultimo));
            }
            for (int i = 1; i <= grupos; i++) {
                if (!usado[i]) {
                    return null; // la traducción perdió un dato: mejor no usarla
                }
            }
            return partes;
        }

        String aplicar(String texto) {
            String[] datos = capturar(texto);
            if (datos == null) {
                return null;
            }
            StringBuilder salida = new StringBuilder();
            for (Object parte : destino) {
                if (parte instanceof Integer) {
                    salida.append(datos[(Integer) parte - 1]);
                } else {
                    salida.append((String) parte);
                }
            }
            return salida.toString();
        }

        /**
         * Los datos de cada grupo si {@code texto} es este molde entero, o {@code null}. Elige el mismo reparto que
         * daría la expresión regular {@code ^tramo0(.+?)tramo1(-?\d+)…$} (cada %s lo más corto posible, cada %d lo
         * más largo, en orden), pero en tiempo lineal. La expresión regular, cuando el texto no cuadra, prueba cada
         * forma de repartirlo entre los grupos antes de rendirse, y eso crece sin control con la cantidad de
         * marcadores: con 8 marcadores separados por el mismo texto corto ya tardaba más de 200 ms con solo 40
         * caracteres (H-018). Aquí se calcula primero, de atrás hacia adelante, desde qué posiciones el resto del
         * molde todavía puede cuadrar, y después se elige cada grupo hacia adelante sin volver atrás nunca.
         */
        String[] capturar(String texto) {
            int n = texto.length();
            int grupos = esNumero.length;
            String ultimo = tramos[grupos];
            if (!texto.startsWith(tramos[0]) || !texto.endsWith(ultimo)
                    || n < tramos[0].length() + ultimo.length() + grupos) {
                return null; // descarte rápido: cada grupo tiene al menos un carácter
            }
            int[] finDeCifras = new int[n + 1]; // dónde termina la racha de cifras que empieza en cada posición
            finDeCifras[n] = n;
            for (int i = n - 1; i >= 0; i--) {
                finDeCifras[i] = esCifra(texto.charAt(i)) ? finDeCifras[i + 1] : i;
            }
            // cuadra[g][q]: con lo anterior al grupo g ya leído hasta q, el resto del molde cuadra con texto[q..n)
            boolean[][] cuadra = new boolean[grupos + 1][];
            cuadra[grupos] = new boolean[n + 1];
            cuadra[grupos][n] = true;
            int[] previas = new int[n + 2]; // previas[x]: cuántos cortes válidos hay en [0, x)
            for (int g = grupos - 1; g >= 0; g--) {
                boolean[] despues = cuadra[g + 1];
                String tramo = tramos[g + 1];
                for (int e = 0; e <= n; e++) {
                    previas[e + 1] = previas[e] + (corteValido(texto, e, tramo, despues) ? 1 : 0);
                }
                boolean[] actual = new boolean[n + 1];
                for (int q = 0; q < n; q++) {
                    int desde; // el primer y el último corte posibles del grupo que empieza en q
                    int hasta;
                    if (esNumero[g]) {
                        int cifras = texto.charAt(q) == '-' ? q + 1 : q;
                        desde = cifras + 1;
                        hasta = finDeCifras[cifras < n ? cifras : n];
                    } else {
                        desde = q + 1;
                        hasta = n;
                    }
                    actual[q] = desde <= hasta && previas[hasta + 1] - previas[desde] > 0;
                }
                cuadra[g] = actual;
            }
            int q = tramos[0].length();
            if (!cuadra[0][q]) {
                return null;
            }
            String[] datos = new String[grupos];
            for (int g = 0; g < grupos; g++) {
                String tramo = tramos[g + 1];
                int corte = -1;
                if (esNumero[g]) { // %d: la racha de cifras más larga que deje cuadrar el resto
                    int cifras = texto.charAt(q) == '-' ? q + 1 : q;
                    for (int e = finDeCifras[cifras]; e > cifras; e--) {
                        if (corteValido(texto, e, tramo, cuadra[g + 1])) {
                            corte = e;
                            break;
                        }
                    }
                } else { // %s: el dato más corto que deje cuadrar el resto
                    for (int e = q + 1; e <= n; e++) {
                        if (corteValido(texto, e, tramo, cuadra[g + 1])) {
                            corte = e;
                            break;
                        }
                    }
                }
                if (corte < 0) {
                    return null; // no pasa: `cuadra` ya garantizó que existe
                }
                datos[g] = texto.substring(q, corte);
                q = corte + tramo.length();
            }
            return datos;
        }

        /** Un grupo puede terminar en {@code e}: ahí empieza su tramo, y con el tramo leído el resto cuadra. */
        private static boolean corteValido(String texto, int e, String tramo, boolean[] despues) {
            int siguiente = e + tramo.length();
            if (siguiente > texto.length() || !despues[siguiente] || !texto.startsWith(tramo, e)) {
                return false;
            }
            // como `.` de una expresión regular: un dato no parte en dos un carácter de dos unidades (emoji…)
            return e == 0 || e == texto.length()
                    || !(Character.isHighSurrogate(texto.charAt(e - 1)) && Character.isLowSurrogate(texto.charAt(e)));
        }

        private static boolean esCifra(char c) {
            return c >= '0' && c <= '9'; // como \d sin UNICODE_CHARACTER_CLASS
        }
    }
}
