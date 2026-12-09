# Privacidad

ModpackES no tiene cuentas, no tiene servidores propios y no manda estadísticas de uso. Todo lo que guarda se
queda en tu PC. Solo se conecta a internet en dos casos:

## 1. El motor de traducción que elijas

Al pulsar «Traducir» (o la revisión automática), la app manda al motor que configuraste:

- los textos en inglés del modpack que se van a traducir (misiones, libros, scripts y textos de los mods);
- los términos del glosario que aparecen en esos textos y las instrucciones de traducción;
- el contexto del modpack, si lo escribiste en la app (por ejemplo «granja acogedora, tono amable»);
- en la revisión automática, además, la traducción al español de cada texto revisado;
- tu clave de API, solo a ese servicio.

Con **Gemini** los datos van a Google; con **OpenRouter** o **DeepSeek**, a esos servicios; con un servidor
compatible con OpenAI, a la dirección que escribas. Cada uno los trata según su propia política de privacidad:
revísala antes de usarlo. Con **LM Studio** u **Ollama** en tu PC no sale nada de tu equipo. «Analizar» no manda
nada: el costo se calcula en tu PC.

## 2. El aviso de versión nueva

Al abrir, la app consulta la API pública de GitHub para saber si hay una versión nueva. Solo manda el nombre y
la versión de la app; no descarga ni instala nada. Se desactiva en **Ajustes ▸ Avisar al abrir si hay una
versión nueva**.

## Lo que se queda en tu PC

- La clave de API va al Administrador de credenciales de Windows, nunca a un archivo de texto.
- La memoria de traducciones, el glosario, las preferencias y el registro (`registro.log`, con la clave
  oculta) van a `%LOCALAPPDATA%\traductor-es`.
- «Copiar diagnóstico» copia el registro al portapapeles para que tú decidas si lo pegas en un issue; la app no
  lo envía a ningún lado.

Para borrar todo, desinstala la app y borra la carpeta `%LOCALAPPDATA%\traductor-es`. La clave se quita desde
la app o desde el Administrador de credenciales.

---

## Privacy (English)

ModpackES has no accounts, no servers of its own and sends no usage statistics. Everything it stores stays on
your PC. It only goes online in two cases:

1. **The translation engine you choose.** When you click "Traducir" (or run the automatic review), the app sends
   the modpack's English texts to be translated, the matching glossary terms, the translation instructions, the
   modpack context if you wrote one, and, for the automatic review, the Spanish translation of each reviewed
   text, plus your API key, only to that service: Google for Gemini, OpenRouter, DeepSeek, or the address you enter
   for an OpenAI-compatible server. Each one handles the data under its own privacy policy. With LM Studio or
   Ollama on your PC, nothing leaves your machine. "Analizar" sends nothing.
2. **The new-version notice.** On startup the app queries GitHub's public API for a newer release, sending only
   the app's name and version. Turn it off in **Ajustes ▸ Avisar al abrir si hay una versión nueva**.

The API key is kept in Windows Credential Manager. Translation memory, glossary, preferences and the log (with
the key masked) live in `%LOCALAPPDATA%\traductor-es`. "Copiar diagnóstico" only copies the log to your
clipboard. To remove everything, uninstall the app and delete that folder.
