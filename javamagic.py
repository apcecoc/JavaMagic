__version__ = (1, 0, 0)

#        █████  ██████   ██████ ███████  ██████  ██████   ██████ 
#       ██   ██ ██   ██ ██      ██      ██      ██    ██ ██      
#       ███████ ██████  ██      █████   ██      ██    ██ ██      
#       ██   ██ ██      ██      ██      ██      ██    ██ ██      
#       ██   ██ ██       ██████ ███████  ██████  ██████   ██████
#
#              © Copyright 2025
#           https://t.me/apcecoc
#
# 🔒      Licensed under the GNU AGPLv3
# 🌐 https://www.gnu.org/licenses/agpl-3.0.html

# meta developer: @Loaaal888, @apcecoc

from .. import loader, utils
import asyncio
import subprocess
import tempfile
import os
import html
import io
import re
import zipfile
from telethon import types


@loader.tds
class JavaMagic(loader.Module):
    """☕✨ Магия Java внутри Хикки + постоянные JAR-файлы"""


    strings = {
        "name": "JavaMagic",
        "_cls_doc": "☕✨ Магия Java внутри Хикки + постоянные JAR-файлы",
        "_cmd_doc_jarsave": "Сохранить JAR-файл из ответа под указанным именем",
        "_cmd_doc_jarlist": "Вывести список сохранённых JAR-файлов",
        "_cmd_doc_jarrun": "Выполнить сохранённый JAR-файл",
        "_cmd_doc_jardelete": "Удалить сохранённый JAR-файл",
        "_cmd_doc_jarget": "Отправить сохраненный JAR-файл в виде файла",
        "_cmd_doc_jarbackup": "Создать резервную копию всех JAR-файлов",
        "_cmd_doc_jarrestore": "Восстановить JAR-файлы из резервной копии (ответом на файл)",
        "_cmd_doc_javapi": "Пример: считает π методом Монте-Карло на Java",
        "_cmd_doc_javarun": "Компилировать и запустить Java код, или запустить JAR-файл из ответа. Добавлена поддержка флагов компиляции (укажите flags: или flag: в начале кода, например, flags: -cp, /path/to/lib)",
        "_cmd_doc_javabuild": "Компилировать Java код и отправить JAR-файл. Добавлена поддержка флагов компиляции (укажите flags: или flag: в начале кода, например, flags: -cp, /path/to/lib)",
        "processing": "🔨 <b>Обрабатываю…</b>",
        "result": "🎉 <b>Готово!</b>\n<code>{}</code>",
        "compiler_missing": "❌ <b>javac/java не найден</b>",
        "compile_error": "💥 <b>Ошибка компиляции:</b>\n<code>{}</code>",
        "exec_error": "💥 <b>Ошибка выполнения:</b>\n<code>{}</code>",
        "need_code": "🤔 <b>А где код?</b>",
        "timeout": "⌛️ <b>Превышено время выполнения</b>",
        "empty": "✅ <i>(пустой вывод)</i>",
        "file_too_big": "📁 <b>Файл слишком большой (&gt;8 МБ)</b>",
        "not_executable": "🚫 <b>Не могу выполнить этот файл</b>",
        "build_ok": "🛠️ <b>Компиляция успешна – отправляю JAR-файл…</b>",
        "saved": "✅ <b>Сохранено как</b> <code>{}</code>",
        "already_exists": "⚠️ <b>Такое имя уже занято</b>",
        "invalid_name": "🚫 <b>Недопустимое имя</b>",
        "no_file": "❌ <b>Ответьте на JAR-файл</b>",
        "list_empty": "📂 <b>Список пуст</b>",
        "deleted": "🗑 <b>Удалено</b> <code>{}</code>",
        "no_such": "❓ <b>Нет такого JAR-файла</b>",
        "binary_caption": "🔹 <b>Ваш JAR-файл</b>",
        "timeout_desc": "⏱ Максимальное время выполнения JAR-файла (сек.)",
        "jarget_caption": "🔹 <b>JAR-файл:</b> <code>{}</code>",
        "backup_created": "📦 <b>Резервная копия создана</b>",
        "backup_caption": "📦 <b>Бэкап JAR-файлов JavaMagic</b>\nJAR-файлов: {}",
        "no_zip_reply": "❌ <b>Ответьте на ZIP-архив с бэкапом</b>",
        "not_a_zip": "🚫 <b>Это не ZIP-архив</b>",
        "restore_started": " unpacking <b>Начинаю восстановление...</b>",
        "restore_success": "✅ <b>Восстановлено {} JAR-файлов</b>",
        "restore_failed": "💥 <b>Не удалось восстановить бэкап</b>",
    }

    strings_en = {
        "_cls_doc": "☕✨ Java Magic inside Hikka + persistent JAR files",
        "_cmd_doc_jarsave": "Save a JAR file from a reply under the specified name",
        "_cmd_doc_jarlist": "List all saved JAR files",
        "_cmd_doc_jarrun": "Run a saved JAR file",
        "_cmd_doc_jardelete": "Delete a saved JAR file",
        "_cmd_doc_jarget": "Send a saved JAR file as a file",
        "_cmd_doc_jarbackup": "Create a backup of all JAR files",
        "_cmd_doc_jarrestore": "Restore JAR files from a backup (reply to the file)",
        "_cmd_doc_javapi": "Example: calculates π using Monte Carlo method in Java",
        "_cmd_doc_javarun": "Compile and run Java code, or run a JAR file from a reply. Added support for compilation flags (specify flags: or flag: at the start of the code, e.g., flags: -cp, /path/to/lib)",
        "_cmd_doc_javabuild": "Compile Java code and send the JAR file. Added support for compilation flags (specify flags: or flag: at the start of the code, e.g., flags: -cp, /path/to/lib)",
        "processing": "🔨 <b>Processing…</b>",
        "result": "🎉 <b>Done!</b>\n<code>{}</code>",
        "compiler_missing": "❌ <b>javac/java not found</b>",
        "compile_error": "💥 <b>Compilation error:</b>\n<code>{}</code>",
        "exec_error": "💥 <b>Execution error:</b>\n<code>{}</code>",
        "need_code": "🤔 <b>Where's the code?</b>",
        "timeout": "⌛️ <b>Execution time exceeded</b>",
        "empty": "✅ <i>(empty output)</i>",
        "file_too_big": "📁 <b>File too large (&gt;8 MB)</b>",
        "not_executable": "🚫 <b>Cannot execute this file</b>",
        "build_ok": "🛠️ <b>Compilation successful – sending JAR file…</b>",
        "saved": "✅ <b>Saved as</b> <code>{}</code>",
        "already_exists": "⚠️ <b>Name already taken</b>",
        "invalid_name": "🚫 <b>Invalid name</b>",
        "no_file": "❌ <b>Reply to a JAR file</b>",
        "list_empty": "📂 <b>List is empty</b>",
        "deleted": "🗑 <b>Deleted</b> <code>{}</code>",
        "no_such": "❓ <b>No such JAR file</b>",
        "binary_caption": "🔹 <b>Your JAR file</b>",
        "timeout_desc": "⏱ Maximum execution time for JAR file (seconds)",
        "jarget_caption": "🔹 <b>JAR file:</b> <code>{}</code>",
        "backup_created": "📦 <b>Backup created</b>",
        "backup_caption": "📦 <b>JavaMagic JAR Files Backup</b>\nJAR files: {}",
        "no_zip_reply": "❌ <b>Reply to a ZIP archive with the backup</b>",
        "not_a_zip": "🚫 <b>This is not a ZIP archive</b>",
        "restore_started": " unpacking <b>Starting restore...</b>",
        "restore_success": "✅ <b>Restored {} JAR files</b>",
        "restore_failed": "💥 <b>Failed to restore backup</b>",
    }

    strings_es = {
        "_cls_doc": "☕✨ ¡Magia de Java dentro de Hikka + archivos JAR persistentes!",
        "_cmd_doc_jarsave": "Guardar un archivo JAR desde una respuesta con el nombre especificado",
        "_cmd_doc_jarlist": "Listar todos los archivos JAR guardados",
        "_cmd_doc_jarrun": "Ejecutar un archivo JAR guardado",
        "_cmd_doc_jardelete": "Eliminar un archivo JAR guardado",
        "_cmd_doc_jarget": "Enviar un archivo JAR guardado como archivo",
        "_cmd_doc_jarbackup": "Crear una copia de seguridad de todos los archivos JAR",
        "_cmd_doc_jarrestore": "Restaurar archivos JAR desde una copia de seguridad (responder al archivo)",
        "_cmd_doc_javapi": "Ejemplo: calcula π usando el método de Monte Carlo en Java",
        "_cmd_doc_javarun": "Compilar y ejecutar código Java, o ejecutar un archivo JAR desde una respuesta. Añadido soporte para flags de compilación (especifica flags: o flag: al inicio del código, e.g., flags: -cp, /path/to/lib)",
        "_cmd_doc_javabuild": "Compilar código Java y enviar el archivo JAR. Añadido soporte para flags de compilación (especifica flags: o flag: al inicio del código, e.g., flags: -cp, /path/to/lib)",
        "processing": "🔨 <b>Procesando…</b>",
        "result": "🎉 <b>¡Listo!</b>\n<code>{}</code>",
        "compiler_missing": "❌ <b>javac/java no encontrado</b>",
        "compile_error": "💥 <b>Error de compilación:</b>\n<code>{}</code>",
        "exec_error": "💥 <b>Error de ejecución:</b>\n<code>{}</code>",
        "need_code": "🤔 <b>¿Dónde está el código?</b>",
        "timeout": "⌛️ <b>Tiempo de ejecución excedido</b>",
        "empty": "✅ <i>(salida vacía)</i>",
        "file_too_big": "📁 <b>Archivo demasiado grande (&gt;8 MB)</b>",
        "not_executable": "🚫 <b>No se puede ejecutar este archivo</b>",
        "build_ok": "🛠️ <b>Compilación exitosa – enviando archivo JAR…</b>",
        "saved": "✅ <b>Guardado como</b> <code>{}</code>",
        "already_exists": "⚠️ <b>Nombre ya ocupado</b>",
        "invalid_name": "🚫 <b>Nombre inválido</b>",
        "no_file": "❌ <b>Responde a un archivo JAR</b>",
        "list_empty": "📂 <b>La lista está vacía</b>",
        "deleted": "🗑 <b>Eliminado</b> <code>{}</code>",
        "no_such": "❓ <b>No existe tal archivo JAR</b>",
        "binary_caption": "🔹 <b>Tu archivo JAR</b>",
        "timeout_desc": "⏱ Tiempo máximo de ejecución para archivos JAR (segundos)",
        "jarget_caption": "🔹 <b>Archivo JAR:</b> <code>{}</code>",
        "backup_created": "📦 <b>Copia de seguridad creada</b>",
        "backup_caption": "📦 <b>Copia de seguridad de archivos JAR JavaMagic</b>\nArchivos JAR: {}",
        "no_zip_reply": "❌ <b>Responde a un archivo ZIP con la copia de seguridad</b>",
        "not_a_zip": "🚫 <b>Esto no es un archivo ZIP</b>",
        "restore_started": " unpacking <b>Iniciando restauración...</b>",
        "restore_success": "✅ <b>Restaurados {} archivos JAR</b>",
        "restore_failed": "💥 <b>No se pudo restaurar la copia de seguridad</b>",
    }


    def __init__(self):
        self.config = loader.ModuleConfig(
            loader.ConfigValue(
                "timeout",
                30,
                lambda m: self.strings("timeout_desc"),
                validator=loader.validators.Integer(minimum=0),
            )
        )

    # ---------- Helpers ----------
    def _data_dir(self):
        try:
            return self.get_data_dir()
        except AttributeError:
            path = os.path.join(os.path.expanduser("~"), ".hikka_javamagic")
            os.makedirs(path, exist_ok=True)
            return path

    def _jar_dir(self):
        path = os.path.join(self._data_dir(), "jars")
        os.makedirs(path, exist_ok=True)
        return path

    def _sanitize_name(self, name: str):
        name = name.strip()
        return name if re.fullmatch(r"[\w\-\.]{1,64}", name) else None

    async def _extract_code_from_reply(self, reply):
        # Text message
        if reply.raw_text and not reply.file:
            return reply.raw_text
        # File with possible source
        if not reply or not reply.file:
            return None
        fname = ""
        try:
            if reply.document and reply.document.attributes:
                fname = reply.document.attributes[0].file_name or ""
        except Exception:
            pass
        if fname and not re.search(r"\.(java|txt)$", fname, re.I):
            return None
        if reply.document.size and reply.document.size > 8_000_000:
            return None
        bio = io.BytesIO()
        await reply.download_media(bio)
        try:
            data = bio.getvalue().decode("utf-8", errors="ignore")
        except Exception:
            return None
        return data

    def _clean_code(self, code: str):
        code = code.strip()
        if code.startswith("```"):
            code = code.lstrip("`")
            code = code.split("\n", 1)[1] if "\n" in code else ""
        return code

    # ---------- Permanent JAR files ----------
    @loader.command(
        ru_doc="Сохранить JAR-файл из ответа под указанным именем",
        en_doc="Save a JAR file from a reply under the specified name",
        es_doc="Guardar un archivo JAR desde una respuesta con el nombre especificado"
    )
    async def jarsavecmd(self, message):
        """Сохранить JAR-файл из ответа под указанным именем"""
        name = self._sanitize_name(utils.get_args_raw(message))
        if not name:
            return await utils.answer(message, self.strings("invalid_name"))
        if not (message.is_reply and (reply := await message.get_reply_message()).file):
            return await utils.answer(message, self.strings("no_file"))
        dest = os.path.join(self._jar_dir(), name)
        if os.path.exists(dest):
            return await utils.answer(message, self.strings("already_exists"))
        await utils.answer(message, self.strings("processing"))
        await reply.download_media(dest)
        try:
            os.chmod(dest, 0o755)
        except Exception:
            pass
        await utils.answer(message, self.strings("saved").format(html.escape(name)))

    @loader.command(
        ru_doc="Вывести список сохранённых JAR-файлов",
        en_doc="List all saved JAR files",
        es_doc="Listar todos los archivos JAR guardados"
    )
    async def jarlistcmd(self, message):
        """Вывести список сохранённых JAR-файлов"""
        files = sorted(os.listdir(self._jar_dir()))
        if not files:
            return await utils.answer(message, self.strings("list_empty"))
        listing = "\n".join(f"• {html.escape(f)}" for f in files)
        await utils.answer(message, f"📂 <b>Всего {len(files)}</b>\n{listing}")

    @loader.command(
        ru_doc="Выполнить сохранённый JAR-файл",
        en_doc="Run a saved JAR file",
        es_doc="Ejecutar un archivo JAR guardado"
    )
    async def jarruncmd(self, message):
        """Выполнить сохранённый JAR-файл"""
        name = self._sanitize_name(utils.get_args_raw(message))
        if not name:
            return await utils.answer(message, self.strings("invalid_name"))
        path = os.path.join(self._jar_dir(), name)
        if not os.path.isfile(path):
            return await utils.answer(message, self.strings("no_such"))
        await utils.answer(message, self.strings("processing"))
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, self.__run_jar_sync, path)
        await utils.answer(message, result)

    @loader.command(
        ru_doc="Удалить сохранённый JAR-файл",
        en_doc="Delete a saved JAR file",
        es_doc="Eliminar un archivo JAR guardado"
    )
    async def jardeletecmd(self, message):
        """Удалить сохранённый JAR-файл"""
        name = self._sanitize_name(utils.get_args_raw(message))
        if not name:
            return await utils.answer(message, self.strings("invalid_name"))
        path = os.path.join(self._jar_dir(), name)
        if not os.path.isfile(path):
            return await utils.answer(message, self.strings("no_such"))
        os.remove(path)
        await utils.answer(message, self.strings("deleted").format(html.escape(name)))


    @loader.command(
        ru_doc="Отправить сохраненный JAR-файл в виде файла",
        en_doc="Send a saved JAR file as a file",
        es_doc="Enviar un archivo JAR guardado como archivo"
    )
    async def jargetcmd(self, message):
        """Отправить сохраненный JAR-файл в виде файла"""
        name = self._sanitize_name(utils.get_args_raw(message))
        if not name:
            return await utils.answer(message, self.strings("invalid_name"))
        path = os.path.join(self._jar_dir(), name)
        if not os.path.isfile(path):
            return await utils.answer(message, self.strings("no_such"))
        await self._client.send_file(
            message.peer_id,
            path,
            caption=self.strings("jarget_caption").format(html.escape(name)),
            reply_to=message.id,
        )
        if message.out:
            await message.delete()

    @loader.command(
        ru_doc="Создать резервную копию всех JAR-файлов",
        en_doc="Create a backup of all JAR files",
        es_doc="Crear una copia de seguridad de todos los archivos JAR"
    )
    async def jarbackupcmd(self, message):
        """Создать резервную копию всех JAR-файлов"""
        jar_dir = self._jar_dir()
        files = os.listdir(jar_dir)
        if not files:
            return await utils.answer(message, self.strings("list_empty"))
        await utils.answer(message, self.strings("processing"))
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
            for file in files:
                file_path = os.path.join(jar_dir, file)
                if os.path.isfile(file_path):
                    zip_file.write(file_path, file)
        zip_buffer.seek(0)
        await self._client.send_file(
            message.peer_id,
            zip_buffer,
            attributes=[
                types.DocumentAttributeFilename(file_name="JavaMagic_backup.zip")
            ],
            caption=self.strings("backup_caption").format(len(files)),
            reply_to=message.id,
        )
        await message.delete()

    @loader.command(
        ru_doc="Восстановить JAR-файлы из резервной копии (ответом на файл)",
        en_doc="Restore JAR files from a backup (reply to the file)",
        es_doc="Restaurar archivos JAR desde una copia de seguridad (responder al archivo)"
    )
    async def jarrestorecmd(self, message):
        """Восстановить JAR-файлы из резервной копии"""
        reply = await message.get_reply_message()
        if not (reply and reply.file):
            return await utils.answer(message, self.strings("no_zip_reply"))
        if not (reply.file.mime_type == "application/zip" or reply.file.name.endswith(".zip")):
            return await utils.answer(message, self.strings("not_a_zip"))

        await utils.answer(message, self.strings("restore_started"))
        jar_dir = self._jar_dir()
        zip_buffer = io.BytesIO()
        await reply.download_media(zip_buffer)
        
        try:
            with zipfile.ZipFile(zip_buffer, "r") as zip_file:
                restored_count = 0
                for member in zip_file.infolist():
                    if not member.is_dir():
                        target_path = os.path.join(jar_dir, member.filename)
                        os.makedirs(os.path.dirname(target_path), exist_ok=True)
                        with zip_file.open(member, 'r') as source, open(target_path, 'wb') as target:
                            target.write(source.read())
                        os.chmod(target_path, 0o755)
                        restored_count += 1
            await utils.answer(message, self.strings("restore_success").format(restored_count))
        except Exception as e:
            await utils.answer(message, self.strings("restore_failed") + f"\n<code>{html.escape(str(e))}</code>")



    # ---------- DEMO ----------
    @loader.command(
        ru_doc="Пример: считает π методом Монте-Карло на Java",
        en_doc="Example: calculates π using Monte Carlo method in Java",
        es_doc="Ejemplo: calcula π usando el método de Monte Carlo en Java"
    )
    async def javapicmd(self, message):
        """Пример: считает π методом Монте-Карло на Java"""
        await utils.answer(message, self.strings("processing"))
        source = r"""
import java.util.Random;

public class MonteCarloPi {
    public static void main(String[] args) {
        int N = 2000000;
        int inside = 0;
        Random random = new Random();
        
        for (int i = 0; i < N; i++) {
            double x = random.nextDouble();
            double y = random.nextDouble();
            if (x * x + y * y <= 1) {
                inside++;
            }
        }
        
        System.out.printf("%.6f\n", 4.0 * inside / N);
    }
}"""
        result = await self._compile_and_run(source)
        await utils.answer(message, result)

    # ---------- COMPILE & RUN ----------
    @loader.command(
        ru_doc="Компилировать и запустить Java код, или запустить JAR-файл из ответа. Добавлена поддержка флагов компиляции (укажите flags: или flag: в начале кода, например, flags: -cp, /path/to/lib)",
        en_doc="Compile and run Java code, or run a JAR file from a reply. Added support for compilation flags (specify flags: or flag: at the start of the code, e.g., flags: -cp, /path/to/lib)",
        es_doc="Compilar y ejecutar código Java, o ejecutar un archivo JAR desde una respuesta. Añadido soporte para flags de compilación (especifica flags: o flag: al inicio del código, e.g., flags: -cp, /path/to/lib)"
    )
    async def javaruncmd(self, message):
        """Компилировать и запустить Java код, или запустить JAR-файл из ответа"""
        code = utils.get_args_raw(message)
        if not code and message.is_reply:
            reply = await message.get_reply_message()
            source = await self._extract_code_from_reply(reply)
            if source is not None:
                code = source
            else:
                if reply and reply.file:
                    await utils.answer(message, self.strings("processing"))
                    result = await self._run_file(reply)
                    await utils.answer(message, result)
                    return
        if not code:
            return await utils.answer(message, self.strings("need_code"))
        code = self._clean_code(code)
        # Extract flags if present
        flags = []
        if code.startswith("flags:") or code.startswith("flag:"):
            lines = code.split("\n", 1)
            flags_line = lines[0].replace("flags:", "").replace("flag:", "").strip()
            flags = [f.strip() for f in flags_line.split(",") if f.strip()]
            code = lines[1] if len(lines) > 1 else ""
        await utils.answer(message, self.strings("processing"))
        result = await self._compile_and_run(code, flags)
        await utils.answer(message, result)

    # ---------- ONLY COMPILE & SEND ----------
    @loader.command(
        ru_doc="Компилировать Java код и отправить JAR-файл. Добавлена поддержка флагов компиляции (укажите flags: или flag: в начале кода, например, flags: -cp, /path/to/lib)",
        en_doc="Compile Java code and send the JAR file. Added support for compilation flags (specify flags: or flag: at the start of the code, e.g., flags: -cp, /path/to/lib)",
        es_doc="Compilar código Java y enviar el archivo JAR. Añadido soporte para flags de compilación (especifica flags: o flag: al inicio del código, e.g., flags: -cp, /path/to/lib)"
    )
    async def javabuildcmd(self, message):
        """Компилировать Java код и отправить JAR-файл"""
        code = utils.get_args_raw(message)
        if not code and message.is_reply:
            reply = await message.get_reply_message()
            code = await self._extract_code_from_reply(reply)
        if not code:
            return await utils.answer(message, self.strings("need_code"))
        code = self._clean_code(code)
        # Extract flags if present
        flags = []
        if code.startswith("flags:") or code.startswith("flag:"):
            lines = code.split("\n", 1)
            flags_line = lines[0].replace("flags:", "").replace("flag:", "").strip()
            flags = [f.strip() for f in flags_line.split(",") if f.strip()]
            code = lines[1] if len(lines) > 1 else ""
        await utils.answer(message, self.strings("processing"))
        jar_bytes, err = await self._compile_only(code, flags)
        if err:
            return await utils.answer(message, err)
        await utils.answer(message, self.strings("build_ok"))
        file = await message.client.upload_file(io.BytesIO(jar_bytes), file_name="program.jar")
        await message.client.send_file(message.chat_id, file, caption=self.strings("binary_caption"))

    # ---------- INTERNALS ----------
    async def _compile_and_run(self, source: str, flags: list = []) -> str:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.__compile_and_run_sync, source, flags)

    async def _compile_only(self, source: str, flags: list = []):
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.__compile_only_sync, source, flags)

    def __check_java_tools(self):
        for tool in ("javac", "java"):
            if subprocess.call(["which", tool], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
                return False
        return True

    def __extract_class_name(self, source: str):
        # Try to find public class name
        match = re.search(r'public\s+class\s+(\w+)', source)
        if match:
            return match.group(1)
        # If no public class, try to find any class
        match = re.search(r'class\s+(\w+)', source)
        if match:
            return match.group(1)
        # Default class name
        return "Main"

    def __compile_and_run_sync(self, source: str, flags: list = []) -> str:
        if not self.__check_java_tools():
            return self.strings("compiler_missing")
        
        with tempfile.TemporaryDirectory(prefix="hikka_java_") as tmp:
            class_name = self.__extract_class_name(source)
            src_file = os.path.join(tmp, f"{class_name}.java")
            
            # Write source to file
            with open(src_file, "w", encoding="utf-8") as f:
                f.write(source)
            
            # Compile
            compile_cmd = ["javac"] + flags + [src_file]
            comp = subprocess.run(
                compile_cmd,
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE, 
                text=True, 
                timeout=60,
                cwd=tmp
            )
            
            if comp.returncode != 0:
                err = html.escape((comp.stderr or comp.stdout).strip()[:4096])
                return self.strings("compile_error").format(err or "(no message)")
            
            # Run
            try:
                run = subprocess.run(
                    ["java", class_name],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    timeout=self.config["timeout"],
                    cwd=tmp
                )
            except subprocess.TimeoutExpired:
                return self.strings("timeout")
            
            if run.returncode != 0:
                err = html.escape((run.stderr or run.stdout).strip()[:4096])
                return self.strings("exec_error").format(err or "(no message)")
            
            out = html.escape(run.stdout.strip())
            return self.strings("result").format(out if out else self.strings("empty"))

    def __compile_only_sync(self, source: str, flags: list = []):
        if not self.__check_java_tools():
            return None, self.strings("compiler_missing")
        
        with tempfile.TemporaryDirectory(prefix="hikka_java_") as tmp:
            class_name = self.__extract_class_name(source)
            src_file = os.path.join(tmp, f"{class_name}.java")
            jar_file = os.path.join(tmp, "program.jar")
            
            # Write source to file
            with open(src_file, "w", encoding="utf-8") as f:
                f.write(source)
            
            # Compile
            compile_cmd = ["javac"] + flags + [src_file]
            comp = subprocess.run(
                compile_cmd,
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE, 
                text=True, 
                timeout=60,
                cwd=tmp
            )
            
            if comp.returncode != 0:
                err = html.escape((comp.stderr or comp.stdout).strip()[:4096])
                return None, self.strings("compile_error").format(err or "(no message)")
            
            # Create JAR file
            jar_cmd = ["jar", "cfe", jar_file, class_name, f"{class_name}.class"]
            jar_proc = subprocess.run(
                jar_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=30,
                cwd=tmp
            )
            
            if jar_proc.returncode != 0:
                # If jar command fails, try creating a simple JAR with zip
                try:
                    import zipfile
                    with zipfile.ZipFile(jar_file, 'w') as zf:
                        zf.write(os.path.join(tmp, f"{class_name}.class"), f"{class_name}.class")
                        # Add manifest
                        manifest = f"Manifest-Version: 1.0\nMain-Class: {class_name}\n"
                        zf.writestr("META-INF/MANIFEST.MF", manifest)
                except Exception as e:
                    return None, self.strings("compile_error").format(f"JAR creation failed: {str(e)}")
            
            # Read JAR file
            try:
                with open(jar_file, "rb") as f:
                    data = f.read()
                return data, None
            except Exception as e:
                return None, self.strings("compile_error").format(f"Failed to read JAR: {str(e)}")

    async def _run_file(self, reply):
        if reply.document.size and reply.document.size > 8_000_000:
            return self.strings("file_too_big")
        
        with tempfile.TemporaryDirectory(prefix="hikka_exec_") as tmp:
            filename = reply.document.attributes[0].file_name or "file.jar"
            path = os.path.join(tmp, filename)
            await reply.download_media(path)
            
            # Check if it's a JAR file
            if filename.endswith('.jar'):
                loop = asyncio.get_event_loop()
                return await loop.run_in_executor(None, self.__run_jar_sync, path)
            else:
                return self.strings("not_executable")

    def __run_jar_sync(self, path):
        try:
            run = subprocess.run(
                ["java", "-jar", path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=self.config["timeout"]
            )
        except subprocess.TimeoutExpired:
            return self.strings("timeout")
        except Exception as e:
            return self.strings("not_executable") + f"\n<code>{html.escape(str(e))}</code>"
        
        if run.returncode != 0:
            err = html.escape((run.stderr or run.stdout).strip()[:4096])
            return self.strings("exec_error").format(err or "(no message)")
        
        out = html.escape(run.stdout.strip())
        return self.strings("result").format(out if out else self.strings("empty"))