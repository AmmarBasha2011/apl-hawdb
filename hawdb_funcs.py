"""مولّد تلقائياً — مكتبة hawdb لـ APL.

مكتبة hawdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hawdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HAWDB_FUNCS = {
    "هاو_دي_بي_اقرأ_ترانساكتيون": "hawdb.ReadTransaction",
    "هاو_دي_بي_اقرأ_ترانساكتيون_أغلق": "hawdb.ReadTransaction.close",
    "هاو_دي_بي_اقرأ_ترانساكتيون_يكسيكوت": "hawdb.ReadTransaction.execute",
    "هاو_دي_بي_اقرأ_ترانساكتيون_يكسيكوت_سقل": "hawdb.ReadTransaction.execute_sql",
    "هاو_دي_بي_بيدانتيك_بارامس": "hawdb.pydantic.params",
    "هاو_دي_بي_بيدانتيك_بارس": "hawdb.pydantic.parse",
    "هاو_دي_بي_ترانساكتيون": "hawdb.Transaction",
    "هاو_دي_بي_ترانساكتيون_رولباك": "hawdb.Transaction.rollback",
    "هاو_دي_بي_ترانساكتيون_كوميت": "hawdb.Transaction.commit",
    "هاو_دي_بي_ترانساكتيون_يكسيكوت": "hawdb.Transaction.execute",
    "هاو_دي_بي_ترانساكتيون_يكسيكوت_سقل": "hawdb.Transaction.execute_sql",
    "هاو_دي_بي_ترانساكتيون_يكسيكوتيماني": "hawdb.Transaction.executemany",
    "هاو_دي_بي_ترانساكتيون_يكسيكوتيماني_سقل": "hawdb.Transaction.executemany_sql",
    "هاو_دي_بي_داتاباس": "hawdb.Database",
    "هاو_دي_بي_داتاباس_أغلق": "hawdb.Database.close",
    "هاو_دي_بي_داتاباس_اقرأ_ترانساكتيون": "hawdb.Database.read_transaction",
    "هاو_دي_بي_داتاباس_ترانساكتيون": "hawdb.Database.transaction",
    "هاو_دي_بي_داتاباس_تشيكبوينت": "hawdb.Database.checkpoint",
    "هاو_دي_بي_داتاباس_ريتينيد_سنابشوت_انسخ": "hawdb.Database.retained_snapshot_copy",
    "هاو_دي_بي_داتاباس_سيتل_بيندينج_ستشيما_تشيكبوينتس": "hawdb.Database.settle_pending_schema_checkpoints",
    "هاو_دي_بي_داتاباس_يكسبلين": "hawdb.Database.explain",
    "هاو_دي_بي_داتاباس_يكسيكوت": "hawdb.Database.execute",
    "هاو_دي_بي_داتاباس_يكسيكوت_ريتينيد": "hawdb.Database.execute_retained",
    "هاو_دي_بي_داتاباس_يكسيكوت_ريتينيد_نود": "hawdb.Database.execute_retained_node",
    "هاو_دي_بي_داتاباس_يكسيكوت_سقل": "hawdb.Database.execute_sql",
    "هاو_دي_بي_داتاباس_يكسيكوتيماني": "hawdb.Database.executemany",
    "هاو_دي_بي_داتاباس_يكسيكوتيماني_سقل": "hawdb.Database.executemany_sql",
    "هاو_دي_بي_دبابي_بروجرامينج_خطأ": "hawdb.dbapi.ProgrammingError",
    "هاو_دي_بي_دبابي_بيانات_خطأ": "hawdb.dbapi.DataError",
    "هاو_دي_بي_دبابي_تاريخ_فروم_تيكس": "hawdb.dbapi.DateFromTicks",
    "هاو_دي_بي_دبابي_تيميستامب_فروم_تيكس": "hawdb.dbapi.TimestampFromTicks",
    "هاو_دي_بي_دبابي_داتاباس_خطأ": "hawdb.dbapi.DatabaseError",
    "هاو_دي_بي_دبابي_كورسور": "hawdb.dbapi.Cursor",
    "هاو_دي_بي_دبابي_كورسور_أغلق": "hawdb.dbapi.Cursor.close",
    "هاو_دي_بي_دبابي_كورسور_سيتاوتبوتسيز": "hawdb.dbapi.Cursor.setoutputsize",
    "هاو_دي_بي_دبابي_كورسور_سيتينبوتسيزيس": "hawdb.dbapi.Cursor.setinputsizes",
    "هاو_دي_بي_دبابي_كورسور_فيتشال": "hawdb.dbapi.Cursor.fetchall",
    "هاو_دي_بي_دبابي_كورسور_فيتشماني": "hawdb.dbapi.Cursor.fetchmany",
    "هاو_دي_بي_دبابي_كورسور_فيتشون": "hawdb.dbapi.Cursor.fetchone",
    "هاو_دي_بي_دبابي_كورسور_يكسيكوت": "hawdb.dbapi.Cursor.execute",
    "هاو_دي_بي_دبابي_كورسور_يكسيكوتيماني": "hawdb.dbapi.Cursor.executemany",
    "هاو_دي_بي_دبابي_كونيكتيون": "hawdb.dbapi.Connection",
    "هاو_دي_بي_دبابي_كونيكتيون_أغلق": "hawdb.dbapi.Connection.close",
    "هاو_دي_بي_دبابي_كونيكتيون_رولباك": "hawdb.dbapi.Connection.rollback",
    "هاو_دي_بي_دبابي_كونيكتيون_كورسور": "hawdb.dbapi.Connection.cursor",
    "هاو_دي_بي_دبابي_كونيكتيون_كوميت": "hawdb.dbapi.Connection.commit",
    "هاو_دي_بي_دبابي_نوت_سوبورتيد_خطأ": "hawdb.dbapi.NotSupportedError",
    "هاو_دي_بي_دبابي_وارنينج": "hawdb.dbapi.Warning",
    "هاو_دي_بي_دبابي_وبيراتيونال_خطأ": "hawdb.dbapi.OperationalError",
    "هاو_دي_بي_دبابي_وقت_فروم_تيكس": "hawdb.dbapi.TimeFromTicks",
    "هاو_دي_بي_دبابي_ينتيجريتي_خطأ": "hawdb.dbapi.IntegrityError",
    "هاو_دي_بي_دبابي_ينتيرفاك_خطأ": "hawdb.dbapi.InterfaceError",
    "هاو_دي_بي_دبابي_ينتيرنال_خطأ": "hawdb.dbapi.InternalError",
    "هاو_دي_بي_ريتينيد_باتش": "hawdb.RetainedBatch",
    "هاو_دي_بي_ريتينيد_باتش_أغلق": "hawdb.RetainedBatch.close",
    "هاو_دي_بي_ريتينيد_باتش_ريتين": "hawdb.RetainedBatch.retain",
    "هاو_دي_بي_ريتينيد_باتش_سيليكتيون": "hawdb.RetainedBatch.selection",
    "هاو_دي_بي_ريتينيد_باتش_قيمة_انسخ": "hawdb.RetainedBatch.value_copy",
    "هاو_دي_بي_ريتينيد_باتش_كولومن": "hawdb.RetainedBatch.column",
    "هاو_دي_بي_ريتينيد_بوفير": "hawdb.RetainedBuffer",
    "هاو_دي_بي_ريتينيد_بوفير_أغلق": "hawdb.RetainedBuffer.close",
    "هاو_دي_بي_ريتينيد_بوفير_بروفينانك_انسخ": "hawdb.RetainedBuffer.provenance_copy",
    "هاو_دي_بي_ريتينيد_بوفير_ريتين": "hawdb.RetainedBuffer.retain",
    "هاو_دي_بي_ريتينيد_بوفير_سيليكتيون": "hawdb.RetainedBuffer.selection",
    "هاو_دي_بي_ريتينيد_بوفير_فاليديتي": "hawdb.RetainedBuffer.validity",
    "هاو_دي_بي_ريتينيد_خيارات": "hawdb.RetainedOptions",
    "هاو_دي_بي_ريتينيد_كورسور": "hawdb.RetainedCursor",
    "هاو_دي_بي_ريتينيد_كورسور_أغلق": "hawdb.RetainedCursor.close",
    "هاو_دي_بي_ريتينيد_كورسور_التالي_باتش": "hawdb.RetainedCursor.next_batch",
    "هاو_دي_بي_ريتينيد_كورسور_بروفيل_انسخ": "hawdb.RetainedCursor.profile_copy",
    "هاو_دي_بي_ريتينيد_كورسور_ستشيما_انسخ": "hawdb.RetainedCursor.schema_copy",
    "هاو_دي_بي_ريتينيد_نود_عرض": "hawdb.RetainedNodeView",
    "هاو_دي_بي_ريتينيد_نود_عرض_أغلق": "hawdb.RetainedNodeView.close",
    "هاو_دي_بي_ريتينيد_نود_عرض_ريتين": "hawdb.RetainedNodeView.retain",
    "هاو_دي_بي_ريتينيد_نود_عرض_سكالار_انسخ": "hawdb.RetainedNodeView.scalar_copy",
    "هاو_دي_بي_ريتينيد_نود_عرض_عنصر": "hawdb.RetainedNodeView.item",
    "هاو_دي_بي_ريتينيد_نود_عرض_فيلد": "hawdb.RetainedNodeView.field",
    "هاو_دي_بي_ريتينيد_نود_كورسور": "hawdb.RetainedNodeCursor",
    "هاو_دي_بي_ريتينيد_نود_كورسور_أغلق": "hawdb.RetainedNodeCursor.close",
    "هاو_دي_بي_ريتينيد_نود_كورسور_التالي_نود": "hawdb.RetainedNodeCursor.next_node",
    "هاو_دي_بي_كويري_كاونتيرس": "hawdb.QueryCounters",
    "هاو_دي_بي_كويري_كاونتيرس_يحتوي_وبداتيس": "hawdb.QueryCounters.contains_updates",
    "هاو_دي_بي_كويري_نتيجة": "hawdb.QueryResult",
    "هاو_دي_بي_كويري_نتيجة_إلى_ارو": "hawdb.QueryResult.to_arrow",
    "هاو_دي_بي_كويري_نتيجة_إلى_بانداس": "hawdb.QueryResult.to_pandas",
    "هاو_دي_بي_كويري_نتيجة_إلى_بولارس": "hawdb.QueryResult.to_polars",
    "هاو_دي_بي_كويري_نتيجة_فيتشال": "hawdb.QueryResult.fetchall",
    "هاو_دي_بي_كويري_نتيجة_فيتشماني": "hawdb.QueryResult.fetchmany",
    "هاو_دي_بي_كويري_نتيجة_فيتشماني_توبليس": "hawdb.QueryResult.fetchmany_tuples",
    "هاو_دي_بي_كويري_نتيجة_فيتشون": "hawdb.QueryResult.fetchone",
    "هاو_دي_بي_ماجيك_حمّل_يبيثون_يكستينسيون": "hawdb.magic.load_ipython_extension",
    "هاو_دي_بي_ماجيك_ريجيستير": "hawdb.magic.register",
    "هاو_دي_بي_ماجيك_سقل_سيل": "hawdb.magic.sql_cell",
    "هاو_دي_بي_ماجيك_سيفير_سيل": "hawdb.magic.cypher_cell",
    "هاو_دي_بي_ماجيك_سيفير_نتيجة": "hawdb.magic.CypherResult",
    "هاو_دي_بي_ماجيك_هاودب_سطر": "hawdb.magic.hawdb_line",
    "هاو_دي_بي_ماجيك_ونريجيستير": "hawdb.magic.unregister",
    "هاو_دي_بي_ماجيك_ونلود_يبيثون_يكستينسيون": "hawdb.magic.unload_ipython_extension",
}

HAWDB_CONSTS = {
}

IMPORT_MODULES = ['hawdb', 'hawdb.dbapi', 'hawdb.magic', 'hawdb.pydantic']
IMPORT_CHECK = r"(?<![\w.])(?:hawdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HAWDB_HELP = [
    "# hawdb - مكتبة hawdb للغة APL",
]

_HAWDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hawdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HAWDB_CONSTS:
        return HAWDB_CONSTS[word]
    if word in HAWDB_FUNCS:
        return HAWDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HAWDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HAWDB_TOKEN.sub(_hawdb_replace, text)
