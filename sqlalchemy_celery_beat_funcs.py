"""مولّد تلقائياً — مكتبة sqlalchemy_celery_beat لـ APL.

مكتبة sqlalchemy_celery_beat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_celery_beat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_CELERY_BEAT_FUNCS = {
    "سقلالتشيمي_سيليري_بيت_تزكرونتاب_تز_اوار_كرونتاب": "sqlalchemy_celery_beat.tzcrontab.TzAwareCrontab",
    "سقلالتشيمي_سيليري_بيت_تزكرونتاب_تز_اوار_كرونتاب_نوفونك": "sqlalchemy_celery_beat.tzcrontab.TzAwareCrontab.nowfunc",
    "سقلالتشيمي_سيليري_بيت_تزكرونتاب_تز_اوار_كرونتاب_هل_دوي": "sqlalchemy_celery_beat.tzcrontab.TzAwareCrontab.is_due",
    "سقلالتشيمي_سيليري_بيت_تزكرونتاب_ستشيدستات": "sqlalchemy_celery_beat.tzcrontab.schedstate",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_تزامن": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.sync",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_حدّث_فروم_قاموس": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.update_from_dict",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_ريسيرف": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.reserve",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_ستشيدول_تشانجيد": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.schedule_changed",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_ستشيدوليس_يكوال": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.schedules_equal",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_سيتوب_ستشيدول": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.setup_schedule",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_كل_اس_ستشيدول": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.all_as_schedule",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_داتاباس_ستشيدولير_ينستال_افتراضي_ينتريس": "sqlalchemy_celery_beat.schedulers.DatabaseScheduler.install_default_entries",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_ريداكت_دبوري": "sqlalchemy_celery_beat.schedulers.redact_dburi",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_موديل_ينتري": "sqlalchemy_celery_beat.schedulers.ModelEntry",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_موديل_ينتري_إلى_موديل_ستشيدول": "sqlalchemy_celery_beat.schedulers.ModelEntry.to_model_schedule",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_موديل_ينتري_التالي": "sqlalchemy_celery_beat.schedulers.ModelEntry.next",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_موديل_ينتري_ساف": "sqlalchemy_celery_beat.schedulers.ModelEntry.save",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_موديل_ينتري_فروم_ينتري": "sqlalchemy_celery_beat.schedulers.ModelEntry.from_entry",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_موديل_ينتري_هل_دوي": "sqlalchemy_celery_beat.schedulers.ModelEntry.is_due",
    "سقلالتشيمي_سيليري_بيت_سيسيون_أساس": "sqlalchemy_celery_beat.session.Base",
    "سقلالتشيمي_سيليري_بيت_سيسيون_سيسيون_كلينوب": "sqlalchemy_celery_beat.session.session_cleanup",
    "سقلالتشيمي_سيليري_بيت_سيسيون_سيسيون_ماناجير": "sqlalchemy_celery_beat.session.SessionManager",
    "سقلالتشيمي_سيليري_بيت_سيسيون_سيسيون_ماناجير_إنشاء_سيسيون": "sqlalchemy_celery_beat.session.SessionManager.create_session",
    "سقلالتشيمي_سيليري_بيت_سيسيون_سيسيون_ماناجير_بريبار_موديلس": "sqlalchemy_celery_beat.session.SessionManager.prepare_models",
    "سقلالتشيمي_سيليري_بيت_سيسيون_سيسيون_ماناجير_جلب_ينجين": "sqlalchemy_celery_beat.session.SessionManager.get_engine",
    "سقلالتشيمي_سيليري_بيت_سيسيون_سيسيون_ماناجير_سيسيون_فاكتوري": "sqlalchemy_celery_beat.session.SessionManager.session_factory",
    "سقلالتشيمي_سيليري_بيت_كلوكيدستشيدول_كلوكيد": "sqlalchemy_celery_beat.clockedschedule.clocked",
    "سقلالتشيمي_سيليري_بيت_كلوكيدستشيدول_كلوكيد_ريمينينج_يستيمات": "sqlalchemy_celery_beat.clockedschedule.clocked.remaining_estimate",
    "سقلالتشيمي_سيليري_بيت_كلوكيدستشيدول_كلوكيد_هل_دوي": "sqlalchemy_celery_beat.clockedschedule.clocked.is_due",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريود": "sqlalchemy_celery_beat.models.Period",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريوديك_تاسك": "sqlalchemy_celery_beat.models.PeriodicTask",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريوديك_تاسك_تشانجيد": "sqlalchemy_celery_beat.models.PeriodicTaskChanged",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريوديك_تاسك_تشانجيد_آخر_تشانج": "sqlalchemy_celery_beat.models.PeriodicTaskChanged.last_change",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريوديك_تاسك_تشانجيد_تشانجيد": "sqlalchemy_celery_beat.models.PeriodicTaskChanged.changed",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريوديك_تاسك_تشانجيد_حدّث_تشانجيد": "sqlalchemy_celery_beat.models.PeriodicTaskChanged.update_changed",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريوديك_تاسك_تشانجيد_حدّث_فروم_سيسيون": "sqlalchemy_celery_beat.models.PeriodicTaskChanged.update_from_session",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريوديك_تاسك_قبل_أدرج_ور_حدّث": "sqlalchemy_celery_beat.models.PeriodicTask.before_insert_or_update",
    "سقلالتشيمي_سيليري_بيت_موديلس_ستشيدول_موديل": "sqlalchemy_celery_beat.models.ScheduleModel",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_ستشيدول": "sqlalchemy_celery_beat.models.SolarSchedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_ستشيدول_فروم_ستشيدول": "sqlalchemy_celery_beat.models.SolarSchedule.from_schedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت": "sqlalchemy_celery_beat.models.SolarEvent",
    "سقلالتشيمي_سيليري_بيت_موديلس_سيتوب_ليستينير": "sqlalchemy_celery_beat.models.setup_listener",
    "سقلالتشيمي_سيليري_بيت_موديلس_كرونتاب_ستشيدول": "sqlalchemy_celery_beat.models.CrontabSchedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_كرونتاب_ستشيدول_اوار_كرونتاب": "sqlalchemy_celery_beat.models.CrontabSchedule.aware_crontab",
    "سقلالتشيمي_سيليري_بيت_موديلس_كرونتاب_ستشيدول_فروم_ستشيدول": "sqlalchemy_celery_beat.models.CrontabSchedule.from_schedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_كرونتاب_ستشيدول_قبل_أدرج_ور_حدّث": "sqlalchemy_celery_beat.models.CrontabSchedule.before_insert_or_update",
    "سقلالتشيمي_سيليري_بيت_موديلس_كرونتاب_ستشيدول_كرونيكسب": "sqlalchemy_celery_beat.models.CrontabSchedule.cronexp",
    "سقلالتشيمي_سيليري_بيت_موديلس_كلوكيد_ستشيدول": "sqlalchemy_celery_beat.models.ClockedSchedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_كلوكيد_ستشيدول_ستريب_مس": "sqlalchemy_celery_beat.models.ClockedSchedule.strip_ms",
    "سقلالتشيمي_سيليري_بيت_موديلس_كلوكيد_ستشيدول_فروم_ستشيدول": "sqlalchemy_celery_beat.models.ClockedSchedule.from_schedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_موديل_ميكسين": "sqlalchemy_celery_beat.models.ModelMixin",
    "سقلالتشيمي_سيليري_بيت_موديلس_موديل_ميكسين_إنشاء": "sqlalchemy_celery_beat.models.ModelMixin.create",
    "سقلالتشيمي_سيليري_بيت_موديلس_موديل_ميكسين_حدّث": "sqlalchemy_celery_beat.models.ModelMixin.update",
    "سقلالتشيمي_سيليري_بيت_موديلس_ينتيرفال_ستشيدول": "sqlalchemy_celery_beat.models.IntervalSchedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_ينتيرفال_ستشيدول_فروم_ستشيدول": "sqlalchemy_celery_beat.models.IntervalSchedule.from_schedule",
    "سقلالتشيمي_سيليري_بيت_موديلس_ينستانت_ديفاولتس_ليستينير": "sqlalchemy_celery_beat.models.instant_defaults_listener",
    "سقلالتشيمي_سيليري_بيت_وقت_وتيلس_لوكاليز": "sqlalchemy_celery_beat.time_utils.localize",
    "سقلالتشيمي_سيليري_بيت_وقت_وتيلس_نورماليز": "sqlalchemy_celery_beat.time_utils.normalize",
}

SQLALCHEMY_CELERY_BEAT_CONSTS = {
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_ADD_ENTRY_ERROR": "sqlalchemy_celery_beat.schedulers.ADD_ENTRY_ERROR",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_NEVER_CHECK_مهلة": "sqlalchemy_celery_beat.schedulers.NEVER_CHECK_TIMEOUT",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_افتراضي_BEAT_DBURI": "sqlalchemy_celery_beat.schedulers.DEFAULT_BEAT_DBURI",
    "سقلالتشيمي_سيليري_بيت_ستشيدوليرس_افتراضي_MAX_ينتيرفال": "sqlalchemy_celery_beat.schedulers.DEFAULT_MAX_INTERVAL",
    "سقلالتشيمي_سيليري_بيت_سيسيون_بريبار_موديلس_MAX_ريتريس": "sqlalchemy_celery_beat.session.PREPARE_MODELS_MAX_RETRIES",
    "سقلالتشيمي_سيليري_بيت_كلوكيدستشيدول_NEVER_CHECK_مهلة": "sqlalchemy_celery_beat.clockedschedule.NEVER_CHECK_TIMEOUT",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريود_DAYS": "sqlalchemy_celery_beat.models.Period.DAYS",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريود_HOURS": "sqlalchemy_celery_beat.models.Period.HOURS",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريود_ثوانٍ": "sqlalchemy_celery_beat.models.Period.SECONDS",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريود_دقائق": "sqlalchemy_celery_beat.models.Period.MINUTES",
    "سقلالتشيمي_سيليري_بيت_موديلس_بيريود_ميكروسيكوندس": "sqlalchemy_celery_beat.models.Period.MICROSECONDS",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_DAWN_CIVIL": "sqlalchemy_celery_beat.models.SolarEvent.DAWN_CIVIL",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_DAWN_استرونوميكال": "sqlalchemy_celery_beat.models.SolarEvent.DAWN_ASTRONOMICAL",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_DAWN_ناوتيكال": "sqlalchemy_celery_beat.models.SolarEvent.DAWN_NAUTICAL",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_DUSK_CIVIL": "sqlalchemy_celery_beat.models.SolarEvent.DUSK_CIVIL",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_DUSK_استرونوميكال": "sqlalchemy_celery_beat.models.SolarEvent.DUSK_ASTRONOMICAL",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_DUSK_ناوتيكال": "sqlalchemy_celery_beat.models.SolarEvent.DUSK_NAUTICAL",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_SOLAR_NOON": "sqlalchemy_celery_beat.models.SolarEvent.SOLAR_NOON",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_سونريس": "sqlalchemy_celery_beat.models.SolarEvent.SUNRISE",
    "سقلالتشيمي_سيليري_بيت_موديلس_سولار_يفينت_سونسيت": "sqlalchemy_celery_beat.models.SolarEvent.SUNSET",
    "سقلالتشيمي_سيليري_بيت_وقت_وتيلس_NEVER_CHECK_مهلة": "sqlalchemy_celery_beat.time_utils.NEVER_CHECK_TIMEOUT",
}

IMPORT_MODULES = ['sqlalchemy_celery_beat', 'sqlalchemy_celery_beat.clockedschedule', 'sqlalchemy_celery_beat.models', 'sqlalchemy_celery_beat.schedulers', 'sqlalchemy_celery_beat.session', 'sqlalchemy_celery_beat.time_utils', 'sqlalchemy_celery_beat.tzcrontab']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_celery_beat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_CELERY_BEAT_HELP = [
    "# sqlalchemy_celery_beat - مكتبة sqlalchemy_celery_beat للغة APL",
]

_SQLALCHEMY_CELERY_BEAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_celery_beat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_CELERY_BEAT_CONSTS:
        return SQLALCHEMY_CELERY_BEAT_CONSTS[word]
    if word in SQLALCHEMY_CELERY_BEAT_FUNCS:
        return SQLALCHEMY_CELERY_BEAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_CELERY_BEAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_CELERY_BEAT_TOKEN.sub(_sqlalchemy_celery_beat_replace, text)
