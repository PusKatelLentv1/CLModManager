# ============================================================
# CLModManager v1.0_Info(beta)
# Мод-менеджер для игры Caribbean Legend 1.9
# ============================================================

import sys
import os
import json
import csv
import shutil
import zipfile
import datetime
from pathlib import Path
import re
from functools import lru_cache
from typing import Dict, List, Tuple, Optional, Set, Any

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMessageBox, QFileDialog,
    QCheckBox, QSpinBox, QTableWidgetItem, QHeaderView,
    QDialog, QVBoxLayout, QTextBrowser, QPushButton
)
from PySide6.QtCore import Qt, QTimer, QThread, QObject, Signal, QFileSystemWatcher, QUrl
from PySide6.QtGui import QPixmap, QIcon, QColor, QTextCharFormat, QTextCursor, QDesktopServices

def resource_path(relative: str) -> Path:
    if hasattr(sys, '_MEIPASS'):
        return Path(sys._MEIPASS) / relative
    return Path(__file__).resolve().parent / relative

if hasattr(sys, 'frozen'):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent
    sys.path.insert(0, str(BASE_DIR / "assets"))
from CLModManagerGUIInfo import Ui_MainWindow

# ==========================================
# НАСТРОЙКИ И КОНФИГУРАЦИЯ
# ==========================================
APP_NAME = "CLModManager"
APP_VERSION = "v1.0(Info)(beta)"
WINDOW_TITLE = f"{APP_NAME} {APP_VERSION}"

SETTINGS_FILE = BASE_DIR / "settings.json"
LOGS_DIR = BASE_DIR / "logs"
AUTOLOG_FILE = LOGS_DIR / "autolog.txt"
BACKUPS_DIR = BASE_DIR / "backups"
MODS_CSV = BASE_DIR / "mods.csv"
LOCK_FILE = BASE_DIR / ".clmm.lock"
MODS_FOLDER = BASE_DIR / "Mods"
MASTER_BACKUP = BACKUPS_DIR / "master_backup.zip"
APPLIED_FILES_JSON = BACKUPS_DIR / "applied_files.json"
ICONS_DIR = resource_path("assets/icons")
MODS_TXT_DIR = BASE_DIR / "Mods_txt"

for d in [LOGS_DIR, BACKUPS_DIR, MODS_FOLDER]:
    d.mkdir(exist_ok=True)

if not MODS_CSV.exists():
    with open(MODS_CSV, "w", newline="", encoding="utf-8-sig") as f:
        f.write("name,path,enabled,backup_path,priority\n")

# ==========================================
# ЛОГИРОВАНИЕ
# ==========================================
DEBUG_LOGGING = False

# ==========================================
# НАКОПИТЕЛЬ ПРОБЛЕМ (сводка в конце лога)
# ==========================================
_issue_buffer = []
_collecting_issues = False

def issues_start_collect():
    global _issue_buffer, _collecting_issues
    _issue_buffer = []
    _collecting_issues = True

def issues_register(msg: str, level: str = "warning"):
    """Явная регистрация проблемы (например, конфликта) в сводку."""
    if _collecting_issues:
        _issue_buffer.append((level, msg))

def issues_stop_collect():
    global _collecting_issues
    _collecting_issues = False
    return list(_issue_buffer)

def log_message(msg: str, debug: bool = False, color: str = "black", collect: bool = None):
    if debug and not DEBUG_LOGGING:
        return
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    line = f"{timestamp} — {msg}"
    print(line)
    try:  # Отсюда начинается блок автолога
        with open(AUTOLOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass  # Здесь заканчивается - удалить или закомментировать
    if _collecting_issues and (collect if collect is not None else color in ("red", "orange")):
        _issue_buffer.append(("error" if color == "red" else "warning", msg))
    if _log_emitter is not None:
        display_color = "gray" if debug and color == "black" else color
        _log_emitter.emit(line, display_color)
    elif _main_window is not None:
        display_color = "gray" if debug and color == "black" else color
        _main_window.append_log(line, display_color)

# ==========================================
# КОНФИГУРАЦИЯ И СОХРАНЕНИЕ НАСТРОЕК
# ==========================================
def load_settings():
    if SETTINGS_FILE.exists():
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def save_settings(data: dict):
    try:
        existing = {}
        if SETTINGS_FILE.exists():
            try:
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    existing = json.load(f)
            except Exception:
                pass
        existing.update(data)
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(existing, f, ensure_ascii=False, indent=2)
        log_message(tr("settings_saved"))
    except Exception as e:
        log_message(tr("settings_save_error", e=e))

settings = load_settings()
saved_game_path = settings.get("game_path", "")
DEBUG_LOGGING = settings.get("debug_logging", False)
current_lang = settings.get("language", "ru")
game_version = settings.get("game_version", "")

TRANSLATIONS = {
    "ru": {
        "path_caption": "Путь к игре",
        "browse": "Выбрать папку",
        "col_status": "Статус",
        "col_priority": "Приоритет",
        "col_mods": "Список модов",
        "installed": "Отмечено",
        "reset_all": "Сброс\nвсех модов",
        "refresh_list": "Установить\nмоды",
        "logs": "Логи",
        "verbose_log": "Подробный лог",
        "clear_on_install": "Очищать при\nустановке",
        "save_log": "Сохранить лог",
        "clear_log": "Очистить лог",
        "ready": "Готов к работе. Выберите папку с игрой и включите нужные моды.",
        "path_ok": "✅ Папка игры выбрана корректно.",
        "path_fail": "⚠️ Папка с игрой не выбрана или указана неверно!",
        "path_not_found": "⚠️ Папка с игрой не найдена или указана неверно!",
        "path_not_entered": "⚠️ Путь к игре не введён.",
        "path_set": "📂 Путь к игре установлен: {path}",
        "path_invalid": "❌ Указанный путь не является папкой с игрой (нет Program/RESOURCE).",
        "path_updated": "Папка игры обновлена: {folder}",
        "browse_caption": "Укажите КОРНЕВУЮ папку с игрой Caribbean Legend (где лежат Program, RESOURCE и т.д.)",
        "game_path_error": "Папка с игрой не выбрана или указана неверно!\nПроверьте путь к игре.",
        "error": "Ошибка",
        "warning": "Предупреждение",
        "confirm": "Подтверждение",
        "attention": "Внимание",
        "already_running": "Программа уже запущена. Пожалуйста, закройте другой экземпляр перед запуском.",
        "stale_lock_removed": "🔒 Lock-файл устарел (процесс не активен). Удаляю.",
        "about_title": "О программе — {name} {version}",
        "readme_not_found": "Файл README.txt не найден.",
        "close": "Закрыть",
        "backup_create_fail": "Не удалось создать мастер-бэкап!\nМоды не будут применены.",
        "backup_exists": "✅ Мастер-бэкап уже существует: {path}",
        "game_not_found": "❌ Папка игры не найдена, мастер-бэкап не создан.",
        "no_backup_targets": "⚠️ Нет файлов игры для мастер-бэкапа (моды не затрагивают существующих файлов).",
        "empty_backup_created": "💾 Создан пустой мастер-бэкап: {path}",
        "empty_backup_error": "❌ Ошибка создания пустого мастер-бэкапа: {e}",
        "backup_created": "💾 Мастер-бэкап создан: {path} (файлов: {count})",
        "backup_create_error": "❌ Ошибка создания мастер-бэкапа: {e}",
        "backup_not_found_restore": "⚠️ Мастер-бэкап не найден — нечего восстанавливать.",
        "backup_restored": "🔙 Восстановление из мастер-бэкапа: {count} файлов.",
        "backup_restore_error": "❌ Ошибка восстановления из мастер-бэкапа: {e}",
        "backup_deleted": "🗑 Мастер-бэкап удалён (устаревший).",
        "backup_delete_error": "⚠️ Не удалось удалить мастер-бэкап: {e}",
        "backup_read_error": "⚠️ Не удалось прочитать список файлов из мастер-бэкапа: {e}",
        "inactive_file_deleted": "🗑 Удалён файл неактивного мода: {rel}",
        "empty_folder_deleted": "📁 Удалена пустая папка: {name}",
        "file_delete_error": "⚠️ Не удалось удалить {rel}: {e}",
        "inactive_files_cleaned": "🧹 Удалено {count} файлов от неактивных модов.",
        "patch_not_found": "⚠️ Файл патча не найден: {path}",
        "patch_read_error": "❌ Ошибка чтения патча: {e}",
        "target_not_found": "⚠️ Целевой файл не найден: {path}",
        "target_read_error": "❌ Не удалось прочитать целевой файл игры: {e}",
        "patch_written": "✅ Патч записан в: {name} (блоков применено: {count})",
        "patch_write_error": "❌ Ошибка записи файла после применения патча: {e}",
        "file_copied": "➕ Скопирован: {rel}",
        "no_patches": "ℹ️ В моде нет файлов .patch. Пропускаем этап патчинга.",
        "patch_skipped": "⚠️ Пропущен патч {name}: целевой файл не найден ({target}).",
        "conflicts_found": "⚠️ Обнаружено {count} конфликтов файлов между активными модами:",
        "no_conflicts": "✅ Конфликтов файлов между активными модами не обнаружено.",
        "conflict_winner": "     → Победит: {name} (приоритет {pri}, применяется последним)",
        "install_start": "⏳ Начинаю установку всех активных модов...",
        "files_restored": "✅ Файлы игры восстановлены.",
        "no_active_mods": "✅ Нет активных модов. Игра в ванильном состоянии.",
        "restore_fail_abort": "❌ Не удалось восстановить файлы игры. Прерываю.",
        "no_backup_warn": "⚠️ Резервная копия не найдена. Файлы не восстановлены.",
        "cleanup_done": "🧹 Очистка неактивных файлов завершена.",
        "mod_apply_error": "⚠️ Ошибка при применении мода {name}. Откатываю изменения этого мода...",
        "snapshot_restore_error": "⚠️ Не удалось восстановить {rel} из снапшота: {e}",
        "mod_rolled_back": "🔙 Изменения мода {name} откачены. Продолжаю со следующими модами.",
        "install_done": "✅ Готово: файлов {files}, патчей {patches}, WML-замен {wml}.",
        "install_done_errors": "⚠️ Готово с ошибками: файлов {files}, патчей {patches}, WML-замен {wml}.",
        "install_failed_mods": "❌ Не удалось применить: {names}",
        "mods_folder_not_found": "❌ Папка Mods не найдена по пути: {path}",
        "mods_scan_error": "Ошибка сканирования папки Mods: {e}",
        "mods_found": "✅ Найдено {count} модов в: {path}",
        "mods_csv_read_error": "Ошибка чтения mods.csv: {e}",
        "untitled": "Без названия",
        "mods_saved": "Список модов сохранён в mods.csv",
        "mods_save_error": "Ошибка записи mods.csv: {e}",
        "settings_saved": "Настройки сохранены.",
        "settings_save_error": "Не удалось сохранить настройки: {e}",
        "debug_on": "ВКЛ",
        "debug_off": "ВЫКЛ",
        "debug_status": "🎛 Подробные логи: {status}",
        "log_save_title": "Сохранение лога",
        "log_empty": "Лог пуст — нечего сохранять.",
        "log_save_dialog": "Сохранить лог",
        "text_files": "Текстовые файлы (*.txt)",
        "log_saved": "📝 Лог сохранён: {path}",
        "log_save_error": "Не удалось сохранить лог:\n{e}",
        "installed_label": "Установлено",
        "restoring_files": "Восстановление файлов игры",
        "target_game_folder": "🎮 Целевая папка игры: {path}",
        "enabling_mod": "🔌 Включаем",
        "disabling_mod": "🔌 Выключаем",
        "mod_toggle": "{action} мод: {name}",
        "mod_apply_fail": "Не удалось применить мод {name}.",
        "also_failed": "\nТакже не удалось применить: {names}",
        "mod_applied_others_failed": "Мод {name} применён, но другие моды завершились с ошибкой:\n{names}",
        "reset_start": "⏳ Сброс всех модов: отключаю все галочки и восстанавливаю файлы игры...",
        "reset_done": "✅ Все моды выключены, оригиналы восстановлены, новые файлы удалены.",
        "toggle_enabling": "⏳ Включаю",
        "toggle_disabling": "⏳ Выключаю",
        "file_copy_error": "❌ Ошибка копирования {rel}: {e}",
        "patch_block_applied": "✅ Применён блок патча (найдено {count} строк).",
        "patch_block_not_found": "⚠️ Не удалось применить блок патча (фрагмент не найден в файле).",
        "patch_empty_find": "⚠️ Пустой блок #find в патче: {name}",
        "applied_files_save_error": "⚠️ Не удалось сохранить список применённых файлов: {e}",
        "conflict_priority": "приоритет",
        "info_title": "Информация о моде",
        "btn_open_window": "Открыть в окне",
        "full_info_title": "Описание мода",
        "desc_not_found": "Описание недоступно",
        "info_placeholder": "Выберите мод для просмотра описания",
        "game_version_detected": "🎯 Версия игры: {version}",
        "game_version_not_detected": "⚠️ Не удалось определить версию игры. Нормализация синтаксиса: ВЫКЛ",
        "game_norm_on": "🔧 Нормализация синтаксиса: ВКЛ (версия {version})",
        "game_norm_off": "🔧 Нормализация синтаксиса: ВЫКЛ (версия {version})",
        "install_failed_msg": "❌ Не удалось применить:\n{names}",        
        "summary_header": "📋 СВОДКА ПРОБЛЕМ УСТАНОВКИ",
        "summary_header_reset": "📋 СВОДКА ПРОБЛЕМ СБРОСА",
        "summary_errors": "Ошибки: {count}",
        "summary_warnings": "Предупреждения: {count}",
        "summary_details": "Подробности:",
        "summary_none": "✅ Проблем при установке не обнаружено.",
        "summary_none_reset": "✅ Проблем не обнаружено.",
        "summary_conflict": "{filepath}: {names} → победит {winner} (приоритет {pri})",        
    },
    "en": {
        "path_caption": "Game path",
        "browse": "Browse folder",
        "col_status": "Status",
        "col_priority": "Priority",
        "col_mods": "Mods list",
        "installed": "Marked",
        "reset_all": "Reset\nall mods",
        "refresh_list": "Install\nmods",
        "logs": "Logs",
        "verbose_log": "Verbose log",
        "clear_on_install": "Clear on\ninstall",
        "save_log": "Save log",
        "clear_log": "Clear log",
        "ready": "Ready. Select game folder and enable desired mods.",
        "path_ok": "✅ Game folder selected correctly.",
        "path_fail": "⚠️ Game folder not selected or invalid!",
        "path_not_found": "⚠️ Game folder not found or invalid!",
        "path_not_entered": "⚠️ Game path not entered.",
        "path_set": "📂 Game path set: {path}",
        "path_invalid": "❌ Specified path is not a game folder (no Program/RESOURCE).",
        "path_updated": "Game folder updated: {folder}",
        "browse_caption": "Select the ROOT folder of Caribbean Legend (where Program, RESOURCE, etc. are located)",
        "game_path_error": "Game folder not selected or invalid!\nCheck game path.",
        "error": "Error",
        "warning": "Warning",
        "confirm": "Confirm",
        "attention": "Warning",
        "already_running": "Application is already running. Please close the other instance before starting.",
        "stale_lock_removed": "🔒 Stale lock file (process not active). Removing.",
        "about_title": "About — {name} {version}",
        "readme_not_found": "README.txt not found.",
        "close": "Close",
        "backup_create_fail": "Failed to create master backup!\nMods will not be applied.",
        "backup_exists": "✅ Master backup already exists: {path}",
        "game_not_found": "❌ Game folder not found, master backup not created.",
        "no_backup_targets": "⚠️ No game files for master backup (mods don't affect existing files).",
        "empty_backup_created": "💾 Empty master backup created: {path}",
        "empty_backup_error": "❌ Error creating empty master backup: {e}",
        "backup_created": "💾 Master backup created: {path} (files: {count})",
        "backup_create_error": "❌ Error creating master backup: {e}",
        "backup_not_found_restore": "⚠️ Master backup not found — nothing to restore.",
        "backup_restored": "🔙 Restored from master backup: {count} files.",
        "backup_restore_error": "❌ Error restoring from master backup: {e}",
        "backup_deleted": "🗑 Master backup deleted (stale).",
        "backup_delete_error": "⚠️ Failed to delete master backup: {e}",
        "backup_read_error": "⚠️ Failed to read file list from master backup: {e}",
        "inactive_file_deleted": "🗑 Deleted inactive mod file: {rel}",
        "empty_folder_deleted": "📁 Deleted empty folder: {name}",
        "file_delete_error": "⚠️ Failed to delete {rel}: {e}",
        "inactive_files_cleaned": "🧹 Deleted {count} files from inactive mods.",
        "patch_not_found": "⚠️ Patch file not found: {path}",
        "patch_read_error": "❌ Error reading patch: {e}",
        "target_not_found": "⚠️ Target file not found: {path}",
        "target_read_error": "❌ Failed to read target game file: {e}",
        "patch_written": "✅ Patch written to: {name} (blocks applied: {count})",
        "patch_write_error": "❌ Error writing file after patching: {e}",
        "file_copied": "➕ Copied: {rel}",
        "no_patches": "ℹ️ No .patch files in mod. Skipping patching.",
        "patch_skipped": "⚠️ Skipped patch {name}: target file not found ({target}).",
        "conflicts_found": "⚠️ Detected {count} file conflicts between active mods:",
        "no_conflicts": "✅ No file conflicts between active mods detected.",
        "conflict_winner": "     → Winner: {name} (priority {pri}, applied last)",
        "install_start": "⏳ Starting installation of all active mods...",
        "files_restored": "✅ Game files restored.",
        "no_active_mods": "✅ No active mods. Game is in vanilla state.",
        "restore_fail_abort": "❌ Failed to restore game files. Aborting.",
        "no_backup_warn": "⚠️ Backup not found. Files not restored.",
        "cleanup_done": "🧹 Cleanup of inactive files complete.",
        "mod_apply_error": "⚠️ Error applying mod {name}. Rolling back changes...",
        "snapshot_restore_error": "⚠️ Failed to restore {rel} from snapshot: {e}",
        "mod_rolled_back": "🔙 Changes of mod {name} rolled back. Continuing with next mods.",
        "install_done": "✅ Done: {files} files, {patches} patches, {wml} WML replacements.",
        "install_done_errors": "⚠️ Done with errors: {files} files, {patches} patches, {wml} WML replacements.",
        "install_failed_mods": "❌ Failed to apply: {names}",
        "mods_folder_not_found": "❌ Mods folder not found at: {path}",
        "mods_scan_error": "Error scanning Mods folder: {e}",
        "mods_found": "✅ Found {count} mods in: {path}",
        "mods_csv_read_error": "Error reading mods.csv: {e}",
        "untitled": "Untitled",
        "mods_saved": "Mods list saved to mods.csv",
        "mods_save_error": "Error writing mods.csv: {e}",
        "settings_saved": "Settings saved.",
        "settings_save_error": "Failed to save settings: {e}",
        "debug_on": "ON",
        "debug_off": "OFF",
        "debug_status": "🎛 Verbose logs: {status}",
        "log_save_title": "Save log",
        "log_empty": "Log is empty — nothing to save.",
        "log_save_dialog": "Save log",
        "text_files": "Text files (*.txt)",
        "log_saved": "📝 Log saved: {path}",
        "log_save_error": "Failed to save log:\n{e}",
        "installed_label": "Installed",
        "restoring_files": "Restoring game files",
        "target_game_folder": "🎮 Target game folder: {path}",
        "enabling_mod": "🔌 Enabling",
        "disabling_mod": "🔌 Disabling",
        "mod_toggle": "{action} mod: {name}",
        "mod_apply_fail": "Failed to apply mod {name}.",
        "also_failed": "\nAlso failed: {names}",
        "mod_applied_others_failed": "Mod {name} applied, but other mods finished with errors:\n{names}",
        "reset_start": "⏳ Resetting all mods: disabling checkboxes and restoring game files...",
        "reset_done": "✅ All mods disabled, originals restored, new files removed.",
        "toggle_enabling": "⏳ Enabling",
        "toggle_disabling": "⏳ Disabling",
        "file_copy_error": "❌ Copy error {rel}: {e}",
        "patch_block_applied": "✅ Patch block applied (found {count} lines).",
        "patch_block_not_found": "⚠️ Failed to apply patch block (fragment not found in file).",
        "patch_empty_find": "⚠️ Empty #find block in patch: {name}",
        "applied_files_save_error": "⚠️ Failed to save list of applied files: {e}",
        "conflict_priority": "priority",
        "info_title": "Mod information",
        "btn_open_window": "Open in window",
        "full_info_title": "Mod description",
        "desc_not_found": "Description not available",
        "info_placeholder": "Select a mod to view description",
        "game_version_detected": "🎯 Game version: {version}",
        "game_version_not_detected": "⚠️ Could not detect game version. Syntax normalization: OFF",
        "game_norm_on": "🔧 Syntax normalization: ON (version {version})",
        "game_norm_off": "🔧 Syntax normalization: OFF (version {version})",
        "install_failed_msg": "❌ Failed to apply:\n{names}",        
        "summary_header": "📋 INSTALL ISSUES SUMMARY",
        "summary_header_reset": "📋 RESET ISSUES SUMMARY",
        "summary_errors": "Errors: {count}",
        "summary_warnings": "Warnings: {count}",
        "summary_details": "Details:",
        "summary_none": "✅ No installation issues detected.",
        "summary_none_reset": "✅ No issues detected.",
        "summary_conflict": "{filepath}: {names} → winner: {winner} (priority {pri})",        
    }
}

def tr(key, **kwargs):
    s = TRANSLATIONS.get(current_lang, TRANSLATIONS["ru"]).get(key, key)
    return s.format(**kwargs) if kwargs else s


# ==========================================
# ЗАЩИТА ОТ ДВОЙНОГО ЗАПУСКА
# ==========================================
lock_acquired = False

def _is_process_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except (OSError, ProcessLookupError):
        return False

def acquire_lock():
    global lock_acquired
    if LOCK_FILE.exists():
        stale = False
        try:
            old_pid = int(LOCK_FILE.read_text().strip())
            if not _is_process_alive(old_pid):
                stale = True
        except (ValueError, OSError):
            stale = True
        if stale:
            log_message(tr("stale_lock_removed"), color="orange")
            try:
                LOCK_FILE.unlink()
            except FileNotFoundError:
                pass
        else:
            msg = tr("already_running")
            print(msg)
            QMessageBox.warning(None, tr("attention"), msg)
            return False
    LOCK_FILE.write_text(str(os.getpid()))
    lock_acquired = True
    return True

def release_lock():
    global lock_acquired
    if lock_acquired:
        try:
            LOCK_FILE.unlink()
        except FileNotFoundError:
            pass
        lock_acquired = False

# ==========================================
# МАСТЕР-БЭКАП
# ==========================================
def _collect_wml_file_targets(mod_folder: Path) -> Set[str]:
    targets = set()
    for rep_path in mod_folder.rglob("replacements.py"):
        parts = set(rep_path.parts)
        if "variants" in parts or "__pycache__" in parts or "replacements" in parts:
            continue
        try:
            ns = {}
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", SyntaxWarning)
                exec(rep_path.read_text(encoding="utf-8"), ns)
            for key_name in ("LINE_REPLACEMENTS", "FILE_LINE_REPLACEMENTS",
                             "FUNCTION_REPLACEMENTS", "FILE_ADDITIONS",
                             "FILE_REPLACEMENTS", "FILE_EXCLUDES"):
                d = ns.get(key_name, {})
                if isinstance(d, dict):
                    targets.update(d.keys())
        except Exception:
            continue
    return targets


def get_all_mod_file_targets(game_path: Path):
    targets = set()
    game_path = game_path.resolve()
    if not MODS_FOLDER.exists():
        return []
    for mod_dir in MODS_FOLDER.iterdir():
        if not mod_dir.is_dir():
            continue
        mod_folder = mod_dir.resolve()
        for root, dirs, files in os.walk(mod_folder):
            parts = set(Path(root).parts)
            if "variants" in parts or "__pycache__" in parts or "replacements" in parts or "WhaleModLoader" in parts:
                continue
            for file in files:
                src = Path(root) / file
                try:
                    rel = src.relative_to(mod_folder)
                except ValueError:
                    continue
                if file.endswith(".patch"):
                    rel = rel.with_suffix("")
                targets.add(str(rel).replace("\\", "/"))
        wml_targets = _collect_wml_file_targets(mod_folder)
        for rel in wml_targets:
            expanded = list(game_path.glob(rel))
            if expanded:
                for p in expanded:
                    if p.is_file():
                        targets.add(
                            str(p.relative_to(game_path)).replace("\\", "/")
                        )
            else:
                targets.add(rel)
    result = []
    for rel in targets:
        target = game_path / rel
        if target.exists() and target.is_file():
            result.append(rel)
    return result

def ensure_master_backup(game_path: Path) -> bool:
    game_path = game_path.resolve()
    if MASTER_BACKUP.exists():
        log_message(tr("backup_exists", path=MASTER_BACKUP))
        return True
    if not game_path.exists():
        log_message(tr("game_not_found"), color="red")
        return False
    targets = get_all_mod_file_targets(game_path)
    if not targets:
        log_message(tr("no_backup_targets"))
        try:
            with zipfile.ZipFile(MASTER_BACKUP, "w", zipfile.ZIP_DEFLATED) as zipf:
                pass
            log_message(tr("empty_backup_created", path=MASTER_BACKUP))
            return True
        except Exception as e:
            log_message(tr("empty_backup_error", e=e), color="red")
            return False
    try:
        with zipfile.ZipFile(MASTER_BACKUP, "w", zipfile.ZIP_DEFLATED) as zipf:
            for rel in targets:
                game_file = game_path / rel
                zipf.write(game_file, rel)
        log_message(tr("backup_created", path=MASTER_BACKUP, count=len(targets)))
        return True
    except Exception as e:
        log_message(tr("backup_create_error", e=e), color="red")
        return False

def restore_master_backup(game_path: Path, only_files: Optional[Set[str]] = None) -> bool:
    game_path = game_path.resolve()
    if not MASTER_BACKUP.exists():
        log_message(tr("backup_not_found_restore"))
        return False
    try:
        restored_count = 0
        with zipfile.ZipFile(MASTER_BACKUP, "r") as zipf:
            names = zipf.namelist()
            if only_files is not None:
                only_normalized = {n.replace("\\", "/") for n in only_files}
                names = [n for n in names if n.replace("\\", "/") in only_normalized]
            for name in names:
                target = game_path / name
                target.parent.mkdir(parents=True, exist_ok=True)
                with zipf.open(name) as src, open(target, "wb") as dst:
                    shutil.copyfileobj(src, dst)
                restored_count += 1
        log_message(tr("backup_restored", count=restored_count))
        return True
    except Exception as e:
        log_message(tr("backup_restore_error", e=e), color="red")
        return False

def invalidate_master_backup():
    try:
        if MASTER_BACKUP.exists():
            MASTER_BACKUP.unlink()
            log_message(tr("backup_deleted"))
    except Exception as e:
        log_message(tr("backup_delete_error", e=e))
    try:
        if APPLIED_FILES_JSON.exists():
            APPLIED_FILES_JSON.unlink()
    except Exception:
        pass

# ==========================================
# ОЧИСТКА НОВЫХ ФАЙЛОВ ОТ НЕАКТИВНЫХ МОДОВ
# ==========================================
def cleanup_new_files(game_path: Path):
    game_path = game_path.resolve()
    if not MASTER_BACKUP.exists():
        return
    try:
        with zipfile.ZipFile(MASTER_BACKUP, "r") as zipf:
            original_files = set(zipf.namelist())
    except Exception as e:
        log_message(tr("backup_read_error", e=e), color="orange")
        return
    mods = load_mods()
    active_mods = [m for m in mods if m["enabled"] and m["mod_path"] and m["mod_path"].exists()]
    active_mods.sort(key=lambda m: m.get("priority", 0))
    inactive_mods = [m for m in mods if not m["enabled"] and m["mod_path"] and m["mod_path"].exists()]
    def collect_mod_files(mod_list):
        result = set()
        for m in mod_list:
            mod_folder = m["mod_path"].resolve()
            for root, dirs, files in os.walk(mod_folder):
                parts = set(Path(root).parts)
                if "variants" in parts or "__pycache__" in parts or "replacements" in parts or "WhaleModLoader" in parts:
                    continue
                for file in files:
                    if file.endswith(".patch"):
                        continue
                    src = Path(root) / file
                    try:
                        rel = src.relative_to(mod_folder)
                    except ValueError:
                        continue
                    result.add(str(rel).replace("\\", "/"))
        return result
    active_files = collect_mod_files(active_mods)
    inactive_files = collect_mod_files(inactive_mods)
    files_to_delete = inactive_files - active_files - original_files
    deleted_count = 0
    for rel in sorted(files_to_delete):
        target = game_path / rel
        if target.exists() and target.is_file():
            try:
                target.unlink()
                deleted_count += 1
                log_message(tr("inactive_file_deleted", rel=rel), debug=True)
                parent = target.parent
                while parent != game_path and parent.exists():
                    try:
                        parent.rmdir()
                        log_message(tr("empty_folder_deleted", name=parent.relative_to(game_path)), debug=True)
                        parent = parent.parent
                    except OSError:
                        break
            except Exception as e:
                log_message(tr("file_delete_error", rel=rel, e=e), color="orange")
    if deleted_count > 0:
        log_message(tr("inactive_files_cleaned", count=deleted_count))

# ==========================================
# ПРИМЕНЕНИЕ PATCH-ФАЙЛОВ
# ==========================================
def _parse_version_tuple(version_str: str) -> Tuple[int, ...]:
    """Парсит строку версии вроде '1.9.0' в кортеж (1, 9, 0)."""
    parts = re.findall(r'\d+', version_str)
    if not parts:
        return (0, 0, 0)
    return tuple(int(p) for p in parts)

def _is_version_ge(ver1: str, ver2: str) -> bool:
    """Сравнивает версии: ver1 >= ver2. При ошибке — False (безопаснее выключить нормализацию)."""
    try:
        t1 = _parse_version_tuple(ver1)
        t2 = _parse_version_tuple(ver2)
        # Дополняем кортежи нулями до одинаковой длины
        max_len = max(len(t1), len(t2))
        t1 = t1 + (0,) * (max_len - len(t1))
        t2 = t2 + (0,) * (max_len - len(t2))
        return t1 >= t2
    except Exception:
        return False

def detect_game_version(game_path: Path) -> str:
    """Читает Program/_LSC_on_off.h (или _mod_on_off.h) и парсит VERSION_NUMBER2."""
    game_path = game_path.resolve()
    candidates = [
        game_path / "Program" / "_LSC_on_off.h",
        game_path / "Program" / "_mod_on_off.h",
    ]
    for header_path in candidates:
        if not header_path.exists():
            continue
        try:
            with open(header_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
            # Ищем #define VERSION_NUMBER2 "ver. 1.9.0 (31.07.26)"
            m = re.search(r'#define\s+VERSION_NUMBER2\s+"([^"]+)"', content)
            if m:
                raw_version = m.group(1)  # "ver. 1.9.0 (31.07.26)"
                # Извлекаем числовую часть: 1.9.0
                nums = re.findall(r'\d+\.\d+(?:\.\d+)?', raw_version)
                if nums:
                    return nums[0]
            # Запасной вариант: VERSION_NUM
            m2 = re.search(r'#define\s+VERSION_NUM\s+(\d+)', content)
            if m2:
                return m2.group(1)
        except Exception:
            continue
    return ""

def _detect_and_log_version(game_path_str: str):
    """Определяет версию игры, сохраняет в settings, выводит в лог."""
    global game_version
    if not game_path_str or not is_valid_game_path(game_path_str):
        game_version = ""
        return
    game_path = Path(game_path_str)
    detected = detect_game_version(game_path)
    if detected:
        game_version = detected
        save_settings({"game_version": detected})
        log_message(tr("game_version_detected", version=detected), color="blue")
        if _is_version_ge(detected, "1.9"):
            log_message(tr("game_norm_on", version=detected), color="blue")
        else:
            log_message(tr("game_norm_off", version=detected), color="orange")
    else:
        game_version = ""
        save_settings({"game_version": ""})
        log_message(tr("game_version_not_detected"), color="orange")

def normalize_line(line: str) -> str:
    line = line.rstrip()
    line = line.replace("\t", "    ")
    if _is_version_ge(game_version, "1.9"):
        line = line.replace("sti(", "int(")
        line = line.replace("stf(", "float(")
        line = line.replace("makeint(", "int(")
        line = line.replace("makefloat(", "float(")
    return line

def replace_in_file(content: list, find_lines: list, replace_lines: list) -> bool:
    if not find_lines:
        return False
    n = len(content)
    m = len(find_lines)
    normalized_find = [normalize_line(l) for l in find_lines]
    has_newlines = any("\n" in l for l in content[:20]) if content else False
    for i in range(n - m + 1):
        match = True
        for j in range(m):
            if normalize_line(content[i + j]) != normalized_find[j]:
                match = False
                break
        if match:
            del content[i:i + m]
            for line in replace_lines:
                if has_newlines and not line.endswith("\n"):
                    line += "\n"
                content.insert(i, line)
                i += 1
            return True
    return False

def apply_patch(patch_path: Path, target_file: Path) -> bool:
    if not patch_path.exists():
        log_message(tr("patch_not_found", path=patch_path), color="orange")
        return False
    try:
        with open(patch_path, "r", encoding="utf-8") as f:
            patch_lines = f.readlines()
    except Exception as e:
        log_message(tr("patch_read_error", e=e), color="red")
        return False
    if not target_file.exists():
        log_message(tr("target_not_found", path=target_file), color="orange")
        return False
    try:
        with open(target_file, "r", encoding="utf-8") as f:
            target_content = f.readlines()
    except Exception as e:
        log_message(tr("target_read_error", e=e), color="red")
        return False
    i = 0
    applied_count = 0
    while i < len(patch_lines):
        line = patch_lines[i].rstrip("\n")
        if line == "#find":
            find_lines = []
            i += 1
            while i < len(patch_lines):
                next_line = patch_lines[i].rstrip("\n")
                if next_line == "#replacewith":
                    break
                find_lines.append(next_line)
                i += 1
            replace_lines = []
            i += 1
            while i < len(patch_lines):
                next_line = patch_lines[i].rstrip("\n")
                if next_line == "#endreplace":
                    break
                replace_lines.append(next_line)
                i += 1
            if find_lines:
                success = replace_in_file(target_content, find_lines, replace_lines)
                if success:
                    applied_count += 1
                    log_message(tr("patch_block_applied", count=len(find_lines)), debug=True)
                else:
                    log_message(tr("patch_block_not_found"), color="orange")
            else:
                log_message(tr("patch_empty_find", name=patch_path.name), color="orange")
        i += 1
    try:
        target_file.parent.mkdir(parents=True, exist_ok=True)
        with open(target_file, "w", encoding="utf-8") as f:
            f.writelines(target_content)
        log_message(tr("patch_written", name=target_file.name, count=applied_count))
        return True
    except Exception as e:
        log_message(tr("patch_write_error", e=e), color="red")
        return False

# ==========================================
# ПРИМЕНЕНИЕ И ОТКАТ
# ==========================================
def apply_mod_files(game_path: Path, mod_folder: Path):
    success = True
    file_count = 0
    game_path = game_path.resolve()
    mod_folder = mod_folder.resolve()
    for root, dirs, files in os.walk(mod_folder):
        parts = set(Path(root).parts)
        if "variants" in parts or "__pycache__" in parts or "replacements" in parts or "WhaleModLoader" in parts:
            continue
        for file in files:
            if file.endswith(".patch"):
                continue
            src = Path(root) / file
            try:
                rel = src.relative_to(mod_folder)
            except ValueError:
                continue
            dst = game_path / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            try:
                shutil.copy2(src, dst)
                file_count += 1
                log_message(tr("file_copied", rel=rel), debug=True)
            except Exception as e:
                log_message(tr("file_copy_error", rel=rel, e=e), color="red")
                success = False
    return success, file_count

def apply_mod_patches(game_path: Path, mod_folder: Path):
    success = True
    patch_count = 0
    game_path = game_path.resolve()
    mod_folder = mod_folder.resolve()
    patch_files = list(mod_folder.rglob("*.patch"))
    if not patch_files:
        log_message(tr("no_patches"))
        return True, 0
    for p_file in patch_files:
        parts = set(p_file.parts)
        if "variants" in parts or "__pycache__" in parts or "replacements" in parts or "WhaleModLoader" in parts:
            continue
        relative_path = p_file.relative_to(mod_folder)
        target_relative = relative_path.with_suffix("")
        target_game_file = game_path / target_relative
        if not target_game_file.exists():
            log_message(tr("patch_skipped", name=p_file.name, target=target_game_file), color="orange")
            continue
        if apply_patch(p_file, target_game_file):
            patch_count += 1
    return success, patch_count
 
# =====================================
#              WML SUPPORT
# =====================================

_WS_MULTI_OPS = (
    "<<=", ">>=", "==", "!=", "<=", ">=", "++", "--", "->", "&&", "||",
    "+=", "-=", "*=", "/=", "%=", "<<", ">>", "&=", "|=", "^=", "::",
)
_WS_SINGLE_OPS = set("()[]{}.,;:+-*/%<>=!&|^?:~")


def _tokenize_ws_source(s: str) -> List[str]:
    tokens, i, n = [], 0, len(s)
    while i < n:
        ch = s[i]
        if ch.isspace():
            i += 1
            continue
        if ch in ('"', "'"):
            quote, j, esc = ch, i + 1, False
            while j < n:
                if esc:
                    esc = False
                elif s[j] == "\\":
                    esc = True
                elif s[j] == quote:
                    j += 1
                    break
                j += 1
            tokens.append(s[i:j])
            i = j
            continue
        op = next((c for c in _WS_MULTI_OPS if s.startswith(c, i)), None)
        if op:
            tokens.append(op)
            i += len(op)
            continue
        if ch in _WS_SINGLE_OPS:
            tokens.append(ch)
            i += 1
            continue
        j = i + 1
        while j < n:
            cj = s[j]
            if cj.isspace() or cj in ('"', "'") or cj in _WS_SINGLE_OPS:
                break
            if any(s.startswith(c, j) for c in _WS_MULTI_OPS):
                break
            j += 1
        tokens.append(s[i:j])
        i = j
    return tokens


def make_ws_agnostic_pattern(text: str) -> re.Pattern:
    s = text.strip()
    if not s:
        return re.compile(r"", re.DOTALL)
    tokens = _tokenize_ws_source(s)
    if not tokens:
        return re.compile(r"", re.DOTALL)
    pattern = r'\s*'.join(re.escape(t) for t in tokens)
    try:
        return re.compile(pattern, re.DOTALL)
    except re.error:
        return re.compile(re.escape(s).replace(r'\ ', r'\s*'), re.DOTALL)


@lru_cache(maxsize=4096)
def cached_ws_pattern(text: str) -> re.Pattern:
    return make_ws_agnostic_pattern(text)

# Idempotent replacement helpers

def _expand_replacement(match: re.Match, replacement: str) -> str:
    rep = "" if replacement is None else str(replacement)
    if chr(92) in rep:
        try:
            return match.expand(rep)
        except (re.error, Exception):
            pass
    return rep


def _repl_present_at(text: str, start: int, replacement: str) -> bool:
    rep = "" if replacement is None else str(replacement)
    if not rep:
        return False
    try:
        return bool(cached_ws_pattern(rep).match(text, start))
    except Exception:
        return text.startswith(rep, start)


def _repl_present_for_match(text: str, match: re.Match, replacement: str) -> bool:
    rep = "" if replacement is None else str(replacement)
    if not rep:
        return False
    start, end = match.start(), match.end()
    if _repl_present_at(text, start, rep):
        return True
    try:
        pat = cached_ws_pattern(rep)
        ws, we = max(0, start - len(rep)), min(len(text), end + len(rep))
        pos = ws
        while pos < we:
            found = pat.search(text, pos, we)
            if not found:
                return False
            if found.start() <= start and found.end() >= end:
                return True
            pos = found.start() + 1
        return False
    except Exception:
        return text.startswith(rep, max(0, end - len(rep)))


def _repl_present_anywhere(text: str, replacement: str) -> bool:
    rep = "" if replacement is None else str(replacement)
    if not rep:
        return False
    try:
        return bool(cached_ws_pattern(rep).search(text))
    except Exception:
        return rep in text


def _subn_first_idempotent(text: str, pat: re.Pattern, replacement: str) -> Tuple[str, int, bool]:
    src = "" if text is None else str(text)
    pos, saw = 0, False
    while True:
        m = pat.search(src, pos)
        if not m:
            return src, 0, saw
        rep = _expand_replacement(m, replacement)
        if _repl_present_for_match(src, m, rep):
            saw = True
            pos = m.end() if m.end() > m.start() else m.start() + 1
            continue
        return src[:m.start()] + rep + src[m.end():], 1, saw


def _subn_all_idempotent(text: str, pat: re.Pattern, replacement: str) -> Tuple[str, int, bool]:
    src = "" if text is None else str(text)
    pos, changed, saw = 0, 0, False
    while True:
        m = pat.search(src, pos)
        if not m:
            return src, changed, saw
        rep = _expand_replacement(m, replacement)
        if _repl_present_for_match(src, m, rep):
            saw = True
            pos = m.end() if m.end() > m.start() else m.start() + 1
            continue
        src = src[:m.start()] + rep + src[m.end():]
        changed += 1
        pos = m.start() + len(rep)    

# File reading with encoding detection (UTF-8 -> CP1251 fallback)

def _detect_encoding(raw: bytes) -> str:
    if raw[:3] == b"\xef\xbb\xbf":
        return "utf-8-sig"
    try:
        raw.decode("utf-8")
        return "utf-8"
    except UnicodeDecodeError:
        pass
    try:
        raw.decode("cp1251")
        return "cp1251"
    except UnicodeDecodeError:
        pass
    return "latin-1"


def read_text_best_effort(path: Path) -> Tuple[str, str]:
    raw = path.read_bytes()
    enc = _detect_encoding(raw)
    return raw.decode(enc, errors="replace"), enc


def write_text_best_effort(path: Path, text: str, encoding: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding=encoding, errors="replace")

# C-style comment stripping and brace scanning

def _strip_c_line_comments(line: str) -> str:
    i, n = 0, len(line)
    while i < n:
        if line[i] == "/" and i + 1 < n:
            if line[i + 1] == "/":
                return line[:i].rstrip()
            if line[i + 1] == "*":
                j = line.find("*/", i + 2)
                if j == -1:
                    return line[:i].rstrip()
                line = line[:i] + " " + line[j + 2:]
                n = len(line)
                continue
        i += 1
    return line


def _scan_c_brace_delta(line: str, in_block: bool = False) -> tuple:
    depth = 0
    i, n = 0, len(line)
    while i < n:
        if in_block:
            j = line.find("*/", i)
            if j == -1:
                return depth, True
            i = j + 2
            in_block = False
            continue
        ch = line[i]
        if ch == "/" and i + 1 < n and line[i + 1] == "/":
            break
        if ch == "/" and i + 1 < n and line[i + 1] == "*":
            j = line.find("*/", i + 2)
            if j == -1:
                return depth, True
            i = j + 2
            continue
        if ch in ('"', "'"):
            quote = ch
            i += 1
            while i < n:
                if line[i] == chr(92):
                    i += 2
                    continue
                if line[i] == quote:
                    break
                i += 1
            i += 1
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        i += 1
    return depth, in_block

# Function search in C source files

def find_c_functions(text: str) -> Dict[str, Tuple[int, int]]:
    """
    Returns {func_name: (start_line, end_line)} for all function
    definitions found in C source.
    start_line = line with opening brace.
    end_line = line with closing brace.
    """
    result: Dict[str, Tuple[int, int]] = {}
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    i, n = 0, len(lines)

    while i < n:
        line = lines[i]
        stripped = _strip_c_line_comments(line).strip()

        m = re.match(
            r'^(?:[A-Za-z_][\w\s\*]*?\s+)([A-Za-z_]\w*)\s*\(',
            stripped,
        )
        if not m:
            if stripped.endswith(';') or not stripped:
                i += 1
                continue
            m = re.match(r'^([A-Za-z_]\w*)\s*\(', stripped)
            if not m:
                i += 1
                continue

        func_name = m.group(1)
        if func_name in ("if", "while", "for", "switch", "return",
                         "sizeof", "else", "do", "case"):
            i += 1
            continue

        brace_line = i
        found_brace = False
        rest = stripped[m.end():]
        if "{" in rest:
            found_brace = True
        else:
            j = i + 1
            while j < n:
                sj = _strip_c_line_comments(lines[j]).strip()
                if not sj:
                    j += 1
                    continue
                if "{" in sj:
                    brace_line = j
                    found_brace = True
                    break
                if re.match(r'^[A-Za-z_]\w+\s*\(', sj):
                    break
                j += 1

        if not found_brace:
            i += 1
            continue

        depth = 0
        in_block = False
        k = brace_line
        while k < n:
            kl = lines[k]
            if k == brace_line:
                part = kl[kl.find("{"):]
                depth, in_block = _scan_c_brace_delta(part, False)
            else:
                d, in_block = _scan_c_brace_delta(kl, in_block)
                depth += d

            if depth <= 0 and k >= brace_line and not in_block:
                result[func_name] = (i, k)
                i = k + 1
                break
            k += 1
        else:
            i += 1

    return result


def _find_wml_replacements_py(mod_folder: Path) -> Optional[Path]:
    for p in mod_folder.rglob("replacements.py"):
        parts = set(p.parts)
        if "variants" in parts or "__pycache__" in parts or "replacements" in parts:
            continue
        return p
    return None


def _exec_wml_replacements(rep_path: Path) -> Optional[dict]:
    try:
        with open(rep_path, "r", encoding="utf-8") as f:
            source = f.read()
        ns = {}
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)
            exec(source, ns)
        return ns
    except Exception as e:
        import traceback
        log_message(f"WML: CRITICAL error executing {rep_path}: {e}", color="red")
        log_message(traceback.format_exc(), color="red")
        return None


def _expand_wml_paths(game_path: Path, rel_path: str) -> List[Path]:
    results = list(game_path.glob(rel_path))
    if not results:
        direct = game_path / rel_path
        if direct.exists() and direct.is_file():
            results = [direct]
    return results


def _resolve_wml_file_ref(rep_path: Path, text: str) -> str:
    """If text is a filename reference, load and return file contents."""
    if not isinstance(text, str):
        return text
    stripped = text.strip()
    if not stripped or '\n' in stripped:
        return text
    if not re.match(r'^[\w\-\.]+\.\w{1,5}$', stripped):
        return text
    base = rep_path.parent / "replacements"
    for d in (base / "lines", base / "functions", base / "files", base):
        candidate = d / stripped
        if candidate.exists() and candidate.is_file():
            try:
                content, _ = read_text_best_effort(candidate)
                return content
            except Exception:
                pass
    return text


def apply_wml_replacements(game_path: Path, mod_folder: Path) -> Tuple[bool, int]:
    game_path = game_path.resolve()
    mod_folder = mod_folder.resolve()

    rep_path = _find_wml_replacements_py(mod_folder)
    if rep_path is None:
        return True, 0

    ns = _exec_wml_replacements(rep_path)
    if ns is None:
        return False, 0

    line_repl = ns.get("LINE_REPLACEMENTS", {})
    file_line_repl = ns.get("FILE_LINE_REPLACEMENTS", {})
    func_repl = ns.get("FUNCTION_REPLACEMENTS", {})
    file_add = ns.get("FILE_ADDITIONS", {})
    file_full = ns.get("FILE_REPLACEMENTS", {})
    file_excl = ns.get("FILE_EXCLUDES", {})

    all_paths = set()
    for d in (line_repl, file_line_repl, func_repl, file_add, file_full, file_excl):
        all_paths.update(d.keys())

    if not all_paths:
        return True, 0

    applied = 0
    success = True

    for rel_path in all_paths:
        if rel_path in file_excl and file_excl[rel_path]:
            continue

        targets = _expand_wml_paths(game_path, rel_path)
        if not targets:
            log_message(f"WML: no files matched pattern '{rel_path}'", color="orange")
            continue

        for target in targets:
            try:
                content, enc = read_text_best_effort(target)
                if content is None:
                    log_message(f"WML: could not read file {target}", color="red")
                    success = False
                    continue
                content = content.replace("\r\n", "\n").replace("\r", "\n")

                modified = False

                if rel_path in file_add:
                    for item in file_add[rel_path]:
                        if not isinstance(item, (list, tuple)) or len(item) < 2:
                            continue
                        pos, text = item[0], item[1]

                        if isinstance(text, str):
                            final_text = text
                        elif isinstance(text, (list, tuple)):
                            final_text = "\n".join(str(x) for x in text if x is not None)
                        elif isinstance(text, dict):
                            final_text = "\n".join(str(v) for v in text.values() if v is not None)
                        else:
                            log_message(f"WML: Skipping invalid addition for {rel_path}: unsupported type {type(text).__name__}", color="orange")
                            continue

                        if not isinstance(final_text, str) or not final_text.strip():
                            continue

                        final_text = _resolve_wml_file_ref(rep_path, final_text)

                        if pos == "begin":
                            content = final_text + "\n" + content
                            modified = True
                            applied += 1
                            log_message(f"WML: Added {len(final_text.splitlines())} lines to BEGIN of {rel_path}", color="green")
                        elif pos == "end":
                            content = content + "\n" + final_text
                            modified = True
                            applied += 1
                            log_message(f"WML: Added {len(final_text.splitlines())} lines to END of {rel_path}", color="green")

                lines = content.split("\n")

                if rel_path in file_line_repl:
                    for item in file_line_repl[rel_path]:
                        if not isinstance(item, (list, tuple)) or len(item) < 2:
                            continue
                        fl = item[0]
                        rl = item[1]
                        if isinstance(fl, (list, tuple)):
                            fl = "\n".join(str(x) for x in fl)
                        if isinstance(rl, (list, tuple)):
                            rl = "\n".join(str(x) for x in rl)
                        fl = _resolve_wml_file_ref(rep_path, fl)
                        rl = _resolve_wml_file_ref(rep_path, rl)
                        _flr_text = "\n".join(lines)
                        _flr_pat = cached_ws_pattern(fl)
                        _flr_new, _flr_cnt, _ = _subn_first_idempotent(_flr_text, _flr_pat, rl.lstrip())
                        if _flr_cnt > 0:
                            lines = _flr_new.split("\n")
                            modified = True
                            applied += 1
                        else:
                            log_message(f"WML: FILE_LINE_REPLACEMENT not matched in {rel_path}", color="orange")

                if rel_path in line_repl:
                    fm = line_repl[rel_path]
                    if fm:
                        for fn, reps in fm.items():
                            joined = "\n".join(lines)
                            funcs = find_c_functions(joined)
                            if fn not in funcs:
                                log_message(f"WML: function '{fn}' not found in {rel_path}", color="orange")
                                continue
                            s, e = funcs[fn]
                            fls = lines[s:e + 1]
                            for item in reps:
                                if not isinstance(item, (list, tuple)) or len(item) < 2:
                                    continue
                                fl = item[0]
                                rl = item[1]
                                if isinstance(fl, (list, tuple)):
                                    fl = "\n".join(str(x) for x in fl)
                                if isinstance(rl, (list, tuple)):
                                    rl = "\n".join(str(x) for x in rl)
                                fl = _resolve_wml_file_ref(rep_path, fl)
                                rl = _resolve_wml_file_ref(rep_path, rl)
                                _lr_text = "\n".join(fls)
                                _lr_pat = cached_ws_pattern(fl)
                                _lr_new, _lr_cnt, _ = _subn_first_idempotent(_lr_text, _lr_pat, rl.lstrip())
                                if _lr_cnt > 0:
                                    fls = _lr_new.split("\n")
                                    modified = True
                                    applied += 1
                                else:
                                    log_message(f"WML: LINE_REPLACEMENT not matched in function '{fn}' in {rel_path}", color="orange")
                            lines[s:e + 1] = fls

                if rel_path in func_repl:
                    fm = func_repl[rel_path]
                    if fm:
                        for fn, new_body in fm.items():
                            joined = "\n".join(lines)
                            funcs = find_c_functions(joined)
                            if fn not in funcs:
                                log_message(f"WML: function '{fn}' not found in {rel_path}", color="orange")
                                continue
                            s, e = funcs[fn]
                            new_body = _resolve_wml_file_ref(rep_path, new_body)
                            nl = new_body.split("\n")
                            lines[s:e + 1] = nl
                            modified = True
                            applied += 1

                if rel_path in file_full:
                    nt = file_full[rel_path]
                    if isinstance(nt, str):
                        resolved = _resolve_wml_file_ref(rep_path, nt)
                        looks_like_ref = bool(re.match(r'^[\w\-\.]+\.\w{1,5}$', nt.strip()))
                        if looks_like_ref and resolved == nt:
                            log_message(f"WML: FILE_REPLACEMENTS {rel_path}: файл-источник '{nt.strip()}' не найден в моде — запись ОТМЕНЕНА", color="red")
                            success = False
                            continue
                        write_text_best_effort(target, resolved, enc)
                        applied += 1
                        log_message(f"WML: файл {target.name} заменён целиком", color="green")
                        continue
                    if isinstance(nt, (list, tuple)):
                        write_text_best_effort(target, "\n".join(str(x) for x in nt), enc)
                        applied += 1
                        continue
                    log_message(f"WML: FILE_REPLACEMENTS {rel_path}: неподдерживаемый тип {type(nt).__name__}", color="orange")

                if modified:
                    write_text_best_effort(target, "\n".join(lines), enc)

            except Exception as e:
                error_msg = f"WML: CRITICAL error processing {target}: {e}"
                log_message(error_msg, color="red")
                log_message(traceback.format_exc(), color="red")
                success = False

    if applied > 0:
        log_message(f"WML: {applied} replacements applied successfully", color="green")
    else:
        log_message("WML: No replacements were applied", color="orange")

    return success, applied

def _load_applied_files() -> Set[str]:
    try:
        if APPLIED_FILES_JSON.exists():
            with open(APPLIED_FILES_JSON, "r", encoding="utf-8") as f:
                return set(json.load(f))
    except Exception:
        pass
    return set()

def _save_applied_files(files: Set[str]):
    try:
        with open(APPLIED_FILES_JSON, "w", encoding="utf-8") as f:
            json.dump(sorted(files), f, ensure_ascii=False, indent=2)
    except Exception as e:
        log_message(tr("applied_files_save_error", e=e), color="orange")

def _collect_single_mod_targets(game_path: Path, mod_folder: Path) -> Set[str]:
    targets = set()
    game_path = game_path.resolve()
    mod_folder = mod_folder.resolve()
    for root, dirs, files in os.walk(mod_folder):
        parts = set(Path(root).parts)
        if "variants" in parts or "__pycache__" in parts or "replacements" in parts or "WhaleModLoader" in parts:
            continue
        for file in files:
            if file.endswith(".patch"):
                # .patch targets are the file without .patch extension
                src = Path(root) / file
                try:
                    rel = src.relative_to(mod_folder).with_suffix("")
                except ValueError:
                    continue
                targets.add(str(rel).replace("\\", "/"))
                continue
            src = Path(root) / file
            try:
                rel = src.relative_to(mod_folder)
            except ValueError:
                continue
            targets.add(str(rel).replace("\\", "/"))
    wml_targets = _collect_wml_file_targets(mod_folder)
    for rel in wml_targets:
        expanded = list(game_path.glob(rel))
        if expanded:
            for p in expanded:
                if p.is_file():
                    targets.add(str(p.relative_to(game_path)).replace("\\", "/"))
        else:
            targets.add(rel)
    return targets

def detect_conflicts(game_path: Path, active_mods: list):
    file_map = {}
    for m in active_mods:
        mod_path = m["mod_path"].resolve()
        targets = _collect_single_mod_targets(game_path, mod_path)
        for t in targets:
            file_map.setdefault(t, []).append((m["name"], m.get("priority", 0)))
    conflicts = {k: v for k, v in file_map.items() if len(v) > 1}
    if conflicts:
        log_message(tr("conflicts_found", count=len(conflicts)))
        for filepath, mods in sorted(conflicts.items()):
            mod_names = ", ".join(f"{name} ({tr('conflict_priority')} {pri})" for name, pri in mods)
            winner = max(mods, key=lambda x: x[1])
            log_message(f"   {filepath}: {mod_names}")
            log_message(tr("conflict_winner", name=winner[0], pri=winner[1]), color="orange", collect=False)
            issues_register(tr("summary_conflict", filepath=filepath, names=mod_names, winner=winner[0], pri=winner[1]), "warning")
    else:
        log_message(tr("no_conflicts"))
    return conflicts


def reapply_all_mods(game_path: Path, on_step=None, on_finish=None):
    game_path = game_path.resolve()
    total_files = 0
    total_patches = 0
    total_wml = 0
    failed_mods = []
    mods = load_mods()
    active_mods = [m for m in mods if m["enabled"] and m["mod_path"] and m["mod_path"].exists()]
    active_mods.sort(key=lambda m: m.get("priority", 0))
    if active_mods:
        ui_log(tr("install_start"), "gray")
    active_mods = [m for m in mods if m["enabled"] and m["mod_path"] and m["mod_path"].exists()]
    active_mods.sort(key=lambda m: m.get("priority", 0))
    if not active_mods:
        if MASTER_BACKUP.exists():
            restore_master_backup(game_path)
            ui_log(tr("files_restored"), "green")
        cleanup_new_files(game_path)
        _save_applied_files(set())
        ui_log(tr("no_active_mods"), "green")
        if on_finish:
            on_finish()
        return True, 0, 0, 0, []
    ui_log(tr("install_start"), "gray")
    detect_conflicts(game_path, active_mods)
    active_targets = set()
    for m in active_mods:
        active_targets.update(_collect_single_mod_targets(game_path, m["mod_path"].resolve()))
    prev_applied = _load_applied_files()
    restore_set = active_targets | prev_applied
    if MASTER_BACKUP.exists():
        if not restore_master_backup(game_path, only_files=restore_set):
            ui_log(tr("restore_fail_abort"), "red")
            if on_finish:
                on_finish()
            return False, 0, 0, 0, [m["name"] for m in active_mods]
        ui_log(tr("files_restored"), "green")
    else:
        ui_log(tr("no_backup_warn"), "orange")
    cleanup_new_files(game_path)
    ui_log(tr("cleanup_done"), "gray")
    all_applied_targets = set()
    for idx, m in enumerate(active_mods, 1):
        mod_name = m["name"]
        mod_path = m["mod_path"].resolve()
        if on_step:
            on_step(idx, mod_name)
        ui_log(f"{mod_name}", "black")
        mod_targets = _collect_single_mod_targets(game_path, mod_path)
        snapshot = {}
        for rel in mod_targets:
            target_file = game_path / rel
            if target_file.exists():
                try:
                    snapshot[rel] = target_file.read_bytes()
                except Exception:
                    snapshot[rel] = None
            else:
                snapshot[rel] = None
        fsuc, fcnt = apply_mod_files(game_path, mod_path)
        psuc, pcnt = apply_mod_patches(game_path, mod_path)
        wsuc, wcnt = apply_wml_replacements(game_path, mod_path)
        total_files += fcnt
        total_patches += pcnt
        total_wml += wcnt
        if not fsuc or not psuc or not wsuc:
            ui_log(tr("mod_apply_error", name=mod_name), "red")
            for rel, snap_content in snapshot.items():
                target_file = game_path / rel
                if snap_content is None:
                    if target_file.exists():
                        try:
                            target_file.unlink()
                        except Exception:
                            pass
                else:
                    try:
                        target_file.parent.mkdir(parents=True, exist_ok=True)
                        target_file.write_bytes(snap_content)
                    except Exception as e:
                        log_message(tr("snapshot_restore_error", rel=rel, e=e), color="red")
            ui_log(tr("mod_rolled_back", name=mod_name), "orange")
            failed_mods.append(mod_name)
            continue
        all_applied_targets.update(mod_targets)
    _save_applied_files(all_applied_targets)
    if on_finish:
        on_finish()
    if not failed_mods:
        ui_log(tr("install_done", files=total_files, patches=total_patches, wml=total_wml), "green")
        return True, total_files, total_patches, total_wml, []
    else:
        ui_log(tr("install_done_errors", files=total_files, patches=total_patches, wml=total_wml), "orange")
        ui_log(tr("install_failed_mods", names=', '.join(failed_mods)), "red")
        return False, total_files, total_patches, total_wml, failed_mods


# ==========================================
# CSV И МОДЫ
# ==========================================
def scan_mods_on_disk():
    found_mods = []
    if not MODS_FOLDER.exists():
        log_message(tr("mods_folder_not_found", path=MODS_FOLDER))
        return found_mods
    try:
        for item in MODS_FOLDER.iterdir():
            if item.is_dir():
                mod_name = item.name
                mod_path_str = f"Mods/{mod_name}"
                found_mods.append({
                    "name": mod_name,
                    "path_str": mod_path_str,
                    "mod_path": item,
                    "enabled": False,
                    "backup_path": None,
                    "exists": True
                })
    except Exception as e:
        log_message(tr("mods_scan_error", e=e))
    log_message(tr("mods_found", count=len(found_mods), path=MODS_FOLDER))
    return found_mods

def load_mods():
    mods = []
    if not MODS_CSV.exists():
        return mods
    try:
        with open(MODS_CSV, "r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                name = row.get("name", tr("untitled"))
                path_str = row.get("path", "")
                enabled = row.get("enabled", "1") == "1"
                backup_path = row.get("backup_path", None)
                priority = int(row.get("priority", 0))
                mod_path = BASE_DIR / path_str if path_str else None
                exists = mod_path.exists() if mod_path else False
                mods.append({
                    "name": name,
                    "path_str": path_str,
                    "mod_path": mod_path,
                    "enabled": enabled,
                    "backup_path": backup_path,
                    "exists": exists,
                    "priority": priority,
                })
    except Exception as e:
        log_message(tr("mods_csv_read_error", e=e))
    return mods

def save_mods(mods):
    try:
        with open(MODS_CSV, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "path", "enabled", "backup_path", "priority"])
            for m in mods:
                writer.writerow([
                    m["name"],
                    m["path_str"],
                    "1" if m["enabled"] else "0",
                    m.get("backup_path") or "",
                    m.get("priority", 0)
                ])
        log_message(tr("mods_saved"))
    except Exception as e:
        log_message(tr("mods_save_error", e=e))

# ==========================================
# ПРОВЕРКА ПУТИ К ИГРЕ
# ==========================================
def is_valid_game_path(path_str: str) -> bool:
    if not path_str:
        return False
    p = Path(path_str)
    return p.exists() and ((p / "Program").exists() or (p / "RESOURCE").exists())

# ==========================================
# UI ЛОГ (глобальная функция-делегат)
# ==========================================
_main_window = None
_log_emitter = None

def ui_log(msg: str, color: str = "black"):
    log_message(msg, color=color)

# ==========================================
# ГЛАВНОЕ ОКНО
# ==========================================
class NoWheelSpinBox(QSpinBox):
    def wheelEvent(self, event):
        event.ignore()

class NumericTableWidgetItem(QTableWidgetItem):
    def __lt__(self, other):
        try:
            return self._sort_value < other._sort_value
        except (ValueError, TypeError, AttributeError):
            return super().__lt__(other)

class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("about_title", name=APP_NAME, version=APP_VERSION))
        self.setMinimumSize(500, 400)

        layout = QVBoxLayout()

        text_browser = QTextBrowser()
        text_browser.setStyleSheet("font-size: 13px;")
        readme_path = BASE_DIR / "README.txt" if not hasattr(sys, 'frozen') else Path(sys.executable).resolve().parent / "README.txt"
        if readme_path.exists():
            with open(readme_path, "r", encoding="utf-8-sig") as f:
                text_browser.setText(f.read())
        else:
            text_browser.setText(tr("readme_not_found"))
        layout.addWidget(text_browser)

        btn_close = QPushButton(tr("close"))
        btn_close.clicked.connect(self.accept)
        btn_close.setDefault(True)
        layout.addWidget(btn_close)

        self.setLayout(layout)

class InstallWorker(QObject):
    log_signal = Signal(str, str)
    step_signal = Signal(int, str)
    finished_signal = Signal(bool, int, int, int, list, str)

    def __init__(self, game_path, mod_name):
        super().__init__()
        self._game_path = game_path
        self._mod_name = mod_name

    def run(self):
        global _log_emitter
        _log_emitter = self.log_signal

        if not ensure_master_backup(self._game_path):
            _log_emitter = None
            self.finished_signal.emit(
                False, 0, 0, 0, [self._mod_name],
                tr("backup_create_fail")
            )
            return

        success, tf, tp, tw, failed = reapply_all_mods(
            self._game_path,
            on_step=lambda idx, name: self.step_signal.emit(idx, name),
            on_finish=lambda: None
        )
        _log_emitter = None
        self.finished_signal.emit(success, tf, tp, tw, failed, "")

class MainWindow(QMainWindow):
    def __init__(self):
        global _main_window, DEBUG_LOGGING
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.resize(1024, 768)
        _main_window = self

        self._mods_data = []
        
        self._priority_save_timer = QTimer()
        self._priority_save_timer.setSingleShot(True)
        self._priority_save_timer.timeout.connect(self.save_mods_list)

        self._install_timer = QTimer()
        self._install_timer.setSingleShot(False)
        self._install_timer.timeout.connect(self._update_install_spinner)
        
        self._install_idx = 0
        self._install_total = 0
        self._install_mod_name = ""
        self._spinner_idx = 0
        self._installing = False
        self._install_thread = None
        self._install_worker = None
        self._toggle_ctx = None

        self._rescan_timer = QTimer()
        self._rescan_timer.setSingleShot(True)
        self._rescan_timer.timeout.connect(self._do_rescan)
        self._pending_sigs = None

        self._watcher = QFileSystemWatcher(self)
        self._watcher.addPath(str(MODS_FOLDER))
        MODS_TXT_DIR.mkdir(exist_ok=True)
        self._watcher.addPath(str(MODS_TXT_DIR))
        self._watcher.directoryChanged.connect(self._on_mods_dir_changed)

        self.ui.versusLabel.setText(APP_VERSION)
        self.setWindowTitle(WINDOW_TITLE)

        self.statusBar().setStyleSheet("font-weight: bold; font-size: 14px;")

        self._build_icon_style()
        self._load_icons()
        self._setup_table()
        self._set_splitters()
        self._connect_signals()

        self.ui.lineGamePath.setText(saved_game_path)
        self.ui.chkVerbose.setChecked(DEBUG_LOGGING)
        self.update_game_path_status()

        self.apply_language()
        ui_log(tr("ready"), "gray")

        self.refresh_mods_list()
        if is_valid_game_path(saved_game_path):
            _detect_and_log_version(saved_game_path)
        self.ui.infoTextBrowser.setPlainText(tr("info_placeholder"))
        
        try:
            AUTOLOG_FILE.unlink()
        except FileNotFoundError:
            pass

    def apply_language(self):
        self.ui.labelPathCaption.setText(tr("path_caption"))
        self.ui.btnBrowse.setText(tr("browse"))
        self.ui.tableMods.horizontalHeaderItem(0).setText(tr("col_status"))
        self.ui.tableMods.horizontalHeaderItem(1).setText(tr("col_priority"))
        self.ui.tableMods.horizontalHeaderItem(2).setText(tr("col_mods"))
        self.ui.labelInstaledCaption.setText(tr("installed"))
        self.ui.btnResetAll.setText(tr("reset_all"))
        self.ui.pushButton_3.setText(tr("refresh_list"))
        self.ui.labelLogsTitle.setText(tr("logs"))
        self.ui.chkVerbose.setText(tr("verbose_log"))
        self.ui.chkClear.setText(tr("clear_on_install"))
        self.ui.pushButton_4.setText(tr("save_log"))
        self.ui.pushButton_5.setText(tr("clear_log"))
        self.ui.labelInfoTitle.setText(tr("info_title"))
        self.ui.pushButton_6.setText(tr("btn_open_window"))        
        self.ui.btnLang.setText("Ru" if current_lang == "ru" else "En")
        current = self.ui.tableMods.currentItem()
        if current:
            self.on_mod_selected(current, None)
        else:
            self.ui.infoTextBrowser.clear()
            self.ui.infoTextBrowser.setPlainText(tr("info_placeholder"))

    def toggle_language(self):
        global current_lang
        current_lang = "en" if current_lang == "ru" else "ru"
        save_settings({"language": current_lang})
        self.apply_language()
        self.update_game_path_status()

    def _build_icon_style(self):
        icons = str(ICONS_DIR).replace("\\", "/")
        icon_style = f"""
        QCheckBox::indicator {{
            width: 32px;
            height: 32px;
        }}
        QCheckBox::indicator:unchecked {{
            image: url({icons}/checkbox_unchecked.png);
        }}
        QCheckBox::indicator:unchecked:hover {{
            image: url({icons}/checkbox_unchecked_hover.png);
        }}
        QCheckBox::indicator:unchecked:pressed {{
            image: url({icons}/checkbox_unchecked_pressed.png);
        }}
        QCheckBox::indicator:checked {{
            image: url({icons}/checkbox_checked.png);
        }}
        QCheckBox::indicator:checked:hover {{
            image: url({icons}/checkbox_checked_hover.png);
        }}
        QCheckBox::indicator:checked:pressed {{
            image: url({icons}/checkbox_checked_pressed.png);
        }}
        QSpinBox::up-arrow {{
            image: url({icons}/arrow_up.png);
            width: 18px;
            height: 18px;
        }}
        QSpinBox::down-arrow {{
            image: url({icons}/arrow_down.png);
            width: 18px;
            height: 18px;
        }}
        QTableWidget::item:selected {{
            background-color: #FF9800;
            color: #000000;
        }}
        QTableWidget::item:selected:!active {{
            background-color: #FFB74D;
            color: #000000;
        }}
        """
        current_style = self.styleSheet()
        self.setStyleSheet(current_style + icon_style)

    def _load_icons(self):
        ship = ICONS_DIR / "Ship.ico"
        if ship.exists():
            pm = QPixmap(str(ship))
            if not pm.isNull():
                self.ui.iconLabel.setPixmap(
                    pm.scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                )
        app_icon = ICONS_DIR / "CLMM5.ico"
        if app_icon.exists():
            self.setWindowIcon(QIcon(str(app_icon)))

    def _setup_table(self):
        table = self.ui.tableMods
        table.setColumnWidth(0, 70)
        table.setColumnWidth(1, 90)
        header = table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Fixed)
        header.setSectionResizeMode(1, QHeaderView.Fixed)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionsMovable(False)
        table.setSortingEnabled(True)

    def _set_splitters(self):
        self.ui.splitter_2.setSizes([400, 380])  # моды слева, логи+потерянные справа 20пикс. отступы
        self.ui.splitter_2.setCollapsible(0, False)
        self.ui.splitter_2.setCollapsible(1, False)
        self.ui.splitter.setSizes([350, 200])  # логи+потерянные 50 отступы
        self.ui.splitter.setCollapsible(0, False)
        self.ui.splitter.setCollapsible(1, False)

    def _connect_signals(self):
        self.ui.btnBrowse.clicked.connect(self.browse_game_folder)
        self.ui.lineGamePath.returnPressed.connect(self.on_enter_in_game_path)
        self.ui.btnResetAll.clicked.connect(self.reset_all_mods)
        self.ui.pushButton_3.clicked.connect(self.install_checked_mods)
        self.ui.chkVerbose.toggled.connect(self.toggle_debug_logging)
        self.ui.pushButton_4.clicked.connect(self.save_log_to_file)
        self.ui.pushButton_5.clicked.connect(self.clear_log)
        self.ui.pushButton_2.clicked.connect(self.open_update_page)        
        self.ui.tableMods.currentItemChanged.connect(self.on_mod_selected)
        self.ui.pushButton_6.clicked.connect(self.show_full_info)        
        self.ui.pushButton.clicked.connect(self.show_about)
        self.ui.btnLang.clicked.connect(self.toggle_language)

    def append_log(self, msg: str, color: str = "black"):
        cursor = self.ui.textLog.textCursor()
        fmt = QTextCharFormat()
        fmt.setForeground(QColor(color))
        cursor.movePosition(QTextCursor.End)
        cursor.insertText(msg + "\n", fmt)
        self.ui.textLog.setTextCursor(cursor)
        self.ui.textLog.ensureCursorVisible()
        QApplication.processEvents()

    def save_log_to_file(self):
        text = self.ui.textLog.toPlainText()
        if not text.strip():
            QMessageBox.information(self, tr("log_save_title"), tr("log_empty"))
            return
        today = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        default_name = f"log_{today}.txt"
        file_path, _ = QFileDialog.getSaveFileName(
            self, tr("log_save_dialog"), str(LOGS_DIR / default_name), tr("text_files")
        )
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(text)
                self.append_log(tr("log_saved", path=file_path), "green")
            except Exception as e:
                QMessageBox.critical(self, tr("error"), tr("log_save_error", e=e))

    def _update_install_spinner(self):
        self._spinner_idx = (self._spinner_idx + 1) % 4
        spinner = "|/-\\"[self._spinner_idx]
        if self._install_total == 0:
            self.statusBar().showMessage(
                f"[ {spinner} ]  {self._install_mod_name}"
            )
        else:
            self.statusBar().showMessage(
                f"{tr('installed_label')} {self._install_idx}/{self._install_total}  [ {spinner} ]  {self._install_mod_name}"
            )

    def _on_install_step(self, idx, name):
        self._install_idx = idx
        self._install_mod_name = name
        self._update_install_spinner()

    def _on_install_finish(self):
        self._install_timer.stop()
        self.statusBar().clearMessage()
        self._installing = False
        self.ui.tableMods.setEnabled(True)
        self.ui.btnResetAll.setEnabled(True)
        self.ui.pushButton_3.setEnabled(True)        

    def clear_log(self):
        self.ui.textLog.clear()

    def _print_issue_summary(self, context: str = "install"):
        issues = issues_stop_collect()
        if not issues:
            if context == "reset":
                ui_log(tr("summary_none_reset"), "green")
            else:
                ui_log(tr("summary_none"), "green")
            return
        errors = [x for x in issues if x[0] == "error"]
        warnings = [x for x in issues if x[0] == "warning"]
        ui_log("", "black")
        header_key = "summary_header_reset" if context == "reset" else "summary_header"
        ui_log(tr(header_key), "orange")
        ui_log(tr("summary_errors", count=len(errors)), "red" if errors else "black")
        ui_log(tr("summary_warnings", count=len(warnings)), "orange" if warnings else "black")
        ui_log(tr("summary_details"), "black")
        for level, text in issues:
            ui_log(("❌ " if level == "error" else "⚠️ ") + text, level)
        ui_log("", "black")

    def show_about(self):
        dialog = AboutDialog(self)
        dialog.exec()

    def open_update_page(self):
        QDesktopServices.openUrl(QUrl("https://www.playground.ru/caribbean_legend/file/caribbean_legend_clmodmanager-1900695"))  # Ссылка на пост с CLMM

    def _load_mod_info_html(self, mod_name):
        txt_path = MODS_TXT_DIR / f"{mod_name}.txt"
        if not txt_path.exists():
            return None
        try:
            with open(txt_path, "r", encoding="utf-8-sig") as f:
                content = f.read()
        except Exception:
            return None
        lines = content.split("\n", 1)
        url = lines[0].strip()
        desc = lines[1].strip() if len(lines) > 1 else ""
        if url.startswith("http"):
            content_html = f'<a href="{url}">{url}</a><br><br>'
            if desc:
                content_html += desc.replace("\n", "<br>")
        else:
            content_html = content.strip().replace("\n", "<br>")
        return content_html

    def on_mod_selected(self, current, previous):
        if current is None:
            self.ui.infoTextBrowser.clear()
            self.ui.infoTextBrowser.setPlainText(tr("info_placeholder"))
            return
        row = current.row()
        name_item = self.ui.tableMods.item(row, 2)
        if not name_item:
            return
        mod_name = name_item.text()
        content_html = self._load_mod_info_html(mod_name)
        if content_html:
            self.ui.infoTextBrowser.setHtml(content_html)
        else:
            self.ui.infoTextBrowser.setPlainText(tr("desc_not_found"))

    def show_full_info(self):
        current = self.ui.tableMods.currentItem()
        if not current:
            return
        row = current.row()
        name_item = self.ui.tableMods.item(row, 2)
        if not name_item:
            return
        mod_name = name_item.text()

        dialog = QDialog(self)
        dialog.setWindowTitle(tr("full_info_title"))
        dialog.setMinimumSize(500, 400)

        layout = QVBoxLayout()

        text_browser = QTextBrowser()
        text_browser.setOpenExternalLinks(True)
        text_browser.setLineWrapMode(QTextBrowser.LineWrapMode.WidgetWidth)

        content_html = self._load_mod_info_html(mod_name)
        if content_html:
            text_browser.setHtml(content_html)
        else:
            text_browser.setPlainText(tr("desc_not_found"))
        layout.addWidget(text_browser)

        btn_close = QPushButton(tr("close"))
        btn_close.clicked.connect(dialog.accept)
        btn_close.setDefault(True)
        layout.addWidget(btn_close)

        dialog.setLayout(layout)
        dialog.exec()

    def _maybe_clear_log(self):
        if self.ui.chkClear.isChecked():
            self.ui.textLog.clear()

    def update_game_path_status(self, path_str: str = ""):
        if not path_str:
            path_str = saved_game_path
        if is_valid_game_path(path_str):
            self.ui.labelGameStatus.setText(tr("path_ok"))
            self.ui.labelGameStatus.setStyleSheet("color: green; font-size: 12px;")
        else:
            self.ui.labelGameStatus.setText(tr("path_fail"))
            self.ui.labelGameStatus.setStyleSheet("color: red; font-size: 12px;")

    def browse_game_folder(self):
        global saved_game_path
        folder = QFileDialog.getExistingDirectory(
            self,
            tr("browse_caption"),
            saved_game_path or "C:\\"
        )
        if folder:
            self.ui.lineGamePath.setText(folder)
            saved_game_path = folder
            save_settings({"game_path": folder})
            log_message(tr("path_updated", folder=folder))
            invalidate_master_backup()
            self.update_game_path_status(folder)
            _detect_and_log_version(folder)
            self.refresh_mods_list()
            
    def on_enter_in_game_path(self):
        global saved_game_path
        path_str = self.ui.lineGamePath.text().strip()
        if not path_str:
            self.append_log(tr("path_not_entered"), "orange")
            return

        # Проверяем валидность пути
        if is_valid_game_path(path_str):
            self.ui.labelGameStatus.setText(tr("path_ok"))
            self.ui.labelGameStatus.setStyleSheet("color: green; font-size: 12px;")
            saved_game_path = path_str
            save_settings({"game_path": saved_game_path})
            invalidate_master_backup()
            self.append_log(tr("path_set", path=saved_game_path), "green")
            _detect_and_log_version(saved_game_path)
            self.refresh_mods_list()
        else:
            self.ui.labelGameStatus.setText(tr("path_not_found"))
            self.ui.labelGameStatus.setStyleSheet("color: red; font-size: 12px;")
            self.append_log(tr("path_invalid"), "red")

    def toggle_debug_logging(self, checked):
        global DEBUG_LOGGING
        DEBUG_LOGGING = checked
        save_settings({"debug_logging": DEBUG_LOGGING})
        status = tr("debug_on") if DEBUG_LOGGING else tr("debug_off")
        log_message(tr("debug_status", status=status))

    def save_mods_list(self):
        mods_to_save = []
        for i in range(self.ui.tableMods.rowCount()):
            chk = self.ui.tableMods.cellWidget(i, 0)
            spin = self.ui.tableMods.cellWidget(i, 1)
            name_item = self.ui.tableMods.item(i, 2)
            mod_name = name_item.text() if name_item else ""

            mod = None
            for m in self._mods_data:
                if m["name"] == mod_name:
                    mod = m
                    break
            if not mod:
                continue
            if not mod.get("mod_path") or not mod["mod_path"].exists():
                continue

            mods_to_save.append({
                "name": mod["name"],
                "path_str": mod["path_str"],
                "enabled": chk.isChecked() if chk else mod["enabled"],
                "backup_path": mod.get("backup_path"),
                "priority": spin.value() if spin else mod.get("priority", 0),
            })
        save_mods(mods_to_save)
        
    def on_priority_changed(self, spinbox, value):
        mod_name = spinbox._mod_name
        for m in self._mods_data:
            if m["name"] == mod_name:
                m["priority"] = value
                break
        for row in range(self.ui.tableMods.rowCount()):
            if self.ui.tableMods.cellWidget(row, 1) is spinbox:
                item = self.ui.tableMods.item(row, 1)
                if item:
                    item._sort_value = value
                break
        self._priority_save_timer.start(1000)  # Таймер отсчёта лога изменения приоритета мсек        

    def refresh_mods_list(self):
        self.ui.tableMods.setSortingEnabled(False)
        self.ui.tableMods.setRowCount(0)
        self._mods_data = []

        mods = load_mods()
        disk_mods = scan_mods_on_disk()
        disk_mods_by_name = {m["name"]: m for m in disk_mods}

        for m in mods:
            if m["name"] in disk_mods_by_name:
                m["mod_path"] = disk_mods_by_name[m["name"]]["mod_path"]
                self._mods_data.append(m)
            else:
                continue

        csv_names = {m["name"] for m in mods}
        for m in disk_mods:
            if m["name"] not in csv_names:
                m["enabled"] = False
                m["backup_path"] = None
                self._mods_data.append(m)

        self.ui.tableMods.setRowCount(len(self._mods_data))
        for row, m in enumerate(self._mods_data):
            chk_item = NumericTableWidgetItem("")
            chk_item._sort_value = 1 if m["enabled"] else 0
            self.ui.tableMods.setItem(row, 0, chk_item)

            chk = QCheckBox()
            chk._mod_name = m["name"]
            chk.setChecked(m["enabled"])
            chk.toggled.connect(lambda checked, idx=row: self.toggle_mod(idx, checked))
            self.ui.tableMods.setCellWidget(row, 0, chk)

            priority = m.get("priority", 0)

            item = NumericTableWidgetItem("")
            item._sort_value = priority
            self.ui.tableMods.setItem(row, 1, item)

            spin = NoWheelSpinBox()
            spin.setRange(0, 999)
            spin.setValue(priority)
            spin.setAlignment(Qt.AlignCenter)
            spin._mod_name = m["name"]
            spin.valueChanged.connect(lambda v, s=spin: self.on_priority_changed(s, v))
            self.ui.tableMods.setCellWidget(row, 1, spin)

            item = QTableWidgetItem(m["name"])
            item.setToolTip(str(m["mod_path"]) if m["mod_path"] else "")
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            self.ui.tableMods.setItem(row, 2, item)

        self.ui.tableMods.setSortingEnabled(True)
        self.save_mods_list()

        enabled_count = sum(1 for m in self._mods_data if m["enabled"])
        self.ui.labelInstaledCount.setText(str(enabled_count))

    def _on_mods_dir_changed(self, path=None):
        if self._installing:
            return
        # если папку удалили и создали заново — вотчер мог потерять её, переподключаем
        watched = {Path(p).name for p in self._watcher.directories()}
        for d in (MODS_FOLDER, MODS_TXT_DIR):
            if d.exists() and d.name not in watched:
                self._watcher.addPath(str(d))
        self._rescan_timer.start(2000)

    def _folder_signature(self, folder: Path):
        """Подпись содержимого папки: (число файлов, суммарный размер, свежий mtime)."""
        total = 0
        count = 0
        latest = 0.0
        for root, dirs, files in os.walk(folder):
            for f in files:
                try:
                    st = (Path(root) / f).stat()
                except OSError:
                    return None
                count += 1
                total += st.st_size
                latest = max(latest, st.st_mtime)
        return (count, total, latest)

    def _folders_stable(self, names) -> bool:
        """Две одинаковые подряд снятые подписи = копирование закончено."""
        sigs = {n: self._folder_signature(MODS_FOLDER / n) for n in names}
        if self._pending_sigs is None or self._pending_sigs != sigs:
            self._pending_sigs = sigs
            return False
        self._pending_sigs = None
        return True

    def _do_rescan(self):
        if self._installing:
            return
        try:
            disk_names = {d.name for d in MODS_FOLDER.iterdir() if d.is_dir()}
        except OSError:
            return
        csv_names = {m["name"] for m in self._mods_data}
        if disk_names == csv_names:
            return
        if not self._folders_stable(disk_names - csv_names):
            self._rescan_timer.start(1000)
            return
        # запоминаем выделение и сортировку
        current_name = None
        if self.ui.tableMods.currentItem():
            it = self.ui.tableMods.item(self.ui.tableMods.currentItem().row(), 2)
            if it:
                current_name = it.text()
        sort_col = self.ui.tableMods.horizontalHeader().sortIndicatorSection()
        sort_order = self.ui.tableMods.horizontalHeader().sortIndicatorOrder()
        self.refresh_mods_list()
        self.ui.tableMods.sortItems(sort_col, sort_order)
        if current_name:
            for r in range(self.ui.tableMods.rowCount()):
                it = self.ui.tableMods.item(r, 2)
                if it and it.text() == current_name:
                    self.ui.tableMods.selectRow(r)
                    break

    def toggle_mod(self, row, checked):
        if self._installing:
            return
        chk = self.ui.tableMods.cellWidget(row, 0)
        if not chk or not hasattr(chk, "_mod_name"):
            return
        mod_name = chk._mod_name
        for m in self._mods_data:
            if m["name"] == mod_name:
                m["enabled"] = checked
                break
        self.save_mods_list()
        enabled_count = sum(1 for m in self._mods_data if m["enabled"])
        self.ui.labelInstaledCount.setText(str(enabled_count))

    def install_checked_mods(self):
        if self._installing:
            return
        global saved_game_path

        if not is_valid_game_path(saved_game_path):
            self.update_game_path_status()
            QMessageBox.critical(self, tr("error"), tr("game_path_error"))
            return

        game_path = Path(saved_game_path).resolve()
        log_message(tr("target_game_folder", path=game_path))

        self._installing = True
        self.ui.tableMods.setEnabled(False)
        self.ui.btnResetAll.setEnabled(False)
        self.ui.pushButton_3.setEnabled(False)
        QApplication.processEvents()

        self._maybe_clear_log()
        issues_start_collect()

        self._install_total = len([m for m in self._mods_data if m["enabled"]])
        self._install_idx = 0
        self._install_mod_name = ""
        self._install_idx = 0
        self._install_timer.start(100)

        self._install_worker = InstallWorker(game_path, "install")
        self._install_thread = QThread()
        self._install_worker.moveToThread(self._install_thread)

        self._install_worker.log_signal.connect(self.append_log)
        self._install_worker.step_signal.connect(self._on_install_step)
        self._install_worker.finished_signal.connect(self._on_install_complete)

        self._install_thread.started.connect(self._install_worker.run)
        self._install_thread.start()

    def _on_install_complete(self, success, total_files, total_patches, total_wml, failed_mods, error_msg):
        if self._install_thread:
            self._install_thread.quit()
            self._install_thread.wait()
            self._install_thread = None
            self._install_worker = None

        self._on_install_finish()
        self._print_issue_summary()

        if error_msg:
            QMessageBox.critical(self, tr("error"), error_msg)
        elif not success and failed_mods:
            QMessageBox.critical(self, tr("error"), tr("install_failed_msg", names=', '.join(failed_mods)))
            names = set(failed_mods)
            for m in self._mods_data:
                if m["name"] in names:
                    m["enabled"] = False

        self.refresh_mods_list()

    def reset_all_mods(self):
        if self._installing:
            return
        global saved_game_path

        if not is_valid_game_path(saved_game_path):
            self.update_game_path_status()
            QMessageBox.critical(self, tr("error"), tr("game_path_error"))
            return

        game_path = Path(saved_game_path).resolve()
        self._maybe_clear_log()
        issues_start_collect()        
        ui_log(tr("reset_start"), "gray")

        for i in range(self.ui.tableMods.rowCount()):
            self._mods_data[i]["enabled"] = False
            chk = self.ui.tableMods.cellWidget(i, 0)
            if chk:
                chk.blockSignals(True)
                chk.setChecked(False)
                chk.blockSignals(False)

        self.save_mods_list()

        if not MASTER_BACKUP.exists():
            ui_log(tr("no_backup_warn"), "orange")
            self._print_issue_summary()
            self.refresh_mods_list()
            return

        self._installing = True
        self.ui.tableMods.setEnabled(False)
        self.ui.btnResetAll.setEnabled(False)
        self.ui.pushButton_3.setEnabled(False)        
        QApplication.processEvents()

        self._install_total = 0
        self._install_idx = 0
        self._install_mod_name = tr("restoring_files")
        self._spinner_idx = 0
        self._install_timer.start(100)

        self._install_worker = InstallWorker(game_path, "reset")
        self._install_thread = QThread()
        self._install_worker.moveToThread(self._install_thread)

        self._install_worker.log_signal.connect(self.append_log)
        self._install_worker.step_signal.connect(self._on_install_step)
        self._install_worker.finished_signal.connect(self._on_reset_complete)

        self._install_thread.started.connect(self._install_worker.run)
        self._install_thread.start()
        
    def _on_reset_complete(self, success, total_files, total_patches, total_wml, failed_mods, error_msg):
        if self._install_thread:
            self._install_thread.quit()
            self._install_thread.wait()
            self._install_thread = None
            self._install_worker = None

        self._on_install_finish()
        self._print_issue_summary(context="reset")
        ui_log(tr("reset_done"), "green")
        self.refresh_mods_list()

    def closeEvent(self, event):
        if self._install_thread and self._install_thread.isRunning():
            self._install_thread.quit()
            self._install_thread.wait()
        release_lock()
        event.accept()

# ==========================================
# ТОЧКА ВХОДА
# ==========================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    if not acquire_lock():
        sys.exit(1)
    try:
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
    finally:
        release_lock()
