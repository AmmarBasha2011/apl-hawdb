Last updated: 2026-12-20

# مكتبة hawdb للغة APL

مكتبة hawdb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hawdb`.

## التثبيت

```
عمار مكتبة تحميل hawdb
```

أو من داخل مشروعك:

```apl
استورد hawdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hawdb`، فلازم تكون متسطبة:

```
pip install hawdb
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 98، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هاو_دي_بي_اقرأ_ترانساكتيون` | `hawdb.ReadTransaction` | دالة |
| `هاو_دي_بي_اقرأ_ترانساكتيون_أغلق` | `hawdb.ReadTransaction.close` | دالة |
| `هاو_دي_بي_اقرأ_ترانساكتيون_يكسيكوت` | `hawdb.ReadTransaction.execute` | دالة |
| `هاو_دي_بي_اقرأ_ترانساكتيون_يكسيكوت_سقل` | `hawdb.ReadTransaction.execute_sql` | دالة |
| `هاو_دي_بي_بيدانتيك_بارامس` | `hawdb.pydantic.params` | دالة |
| `هاو_دي_بي_بيدانتيك_بارس` | `hawdb.pydantic.parse` | دالة |
| `هاو_دي_بي_ترانساكتيون` | `hawdb.Transaction` | دالة |
| `هاو_دي_بي_ترانساكتيون_رولباك` | `hawdb.Transaction.rollback` | دالة |
| `هاو_دي_بي_ترانساكتيون_كوميت` | `hawdb.Transaction.commit` | دالة |
| `هاو_دي_بي_ترانساكتيون_يكسيكوت` | `hawdb.Transaction.execute` | دالة |
| `هاو_دي_بي_ترانساكتيون_يكسيكوت_سقل` | `hawdb.Transaction.execute_sql` | دالة |
| `هاو_دي_بي_ترانساكتيون_يكسيكوتيماني` | `hawdb.Transaction.executemany` | دالة |
| `هاو_دي_بي_ترانساكتيون_يكسيكوتيماني_سقل` | `hawdb.Transaction.executemany_sql` | دالة |
| `هاو_دي_بي_داتاباس` | `hawdb.Database` | دالة |
| `هاو_دي_بي_داتاباس_أغلق` | `hawdb.Database.close` | دالة |
| `هاو_دي_بي_داتاباس_اقرأ_ترانساكتيون` | `hawdb.Database.read_transaction` | دالة |
| `هاو_دي_بي_داتاباس_ترانساكتيون` | `hawdb.Database.transaction` | دالة |
| `هاو_دي_بي_داتاباس_تشيكبوينت` | `hawdb.Database.checkpoint` | دالة |
| `هاو_دي_بي_داتاباس_ريتينيد_سنابشوت_انسخ` | `hawdb.Database.retained_snapshot_copy` | دالة |
| `هاو_دي_بي_داتاباس_سيتل_بيندينج_ستشيما_تشيكبوينتس` | `hawdb.Database.settle_pending_schema_checkpoints` | دالة |
| `هاو_دي_بي_داتاباس_يكسبلين` | `hawdb.Database.explain` | دالة |
| `هاو_دي_بي_داتاباس_يكسيكوت` | `hawdb.Database.execute` | دالة |
| `هاو_دي_بي_داتاباس_يكسيكوت_ريتينيد` | `hawdb.Database.execute_retained` | دالة |
| `هاو_دي_بي_داتاباس_يكسيكوت_ريتينيد_نود` | `hawdb.Database.execute_retained_node` | دالة |
| `هاو_دي_بي_داتاباس_يكسيكوت_سقل` | `hawdb.Database.execute_sql` | دالة |
| `هاو_دي_بي_داتاباس_يكسيكوتيماني` | `hawdb.Database.executemany` | دالة |
| `هاو_دي_بي_داتاباس_يكسيكوتيماني_سقل` | `hawdb.Database.executemany_sql` | دالة |
| `هاو_دي_بي_دبابي_بروجرامينج_خطأ` | `hawdb.dbapi.ProgrammingError` | دالة |
| `هاو_دي_بي_دبابي_بيانات_خطأ` | `hawdb.dbapi.DataError` | دالة |
| `هاو_دي_بي_دبابي_تاريخ_فروم_تيكس` | `hawdb.dbapi.DateFromTicks` | دالة |
| `هاو_دي_بي_دبابي_تيميستامب_فروم_تيكس` | `hawdb.dbapi.TimestampFromTicks` | دالة |
| `هاو_دي_بي_دبابي_داتاباس_خطأ` | `hawdb.dbapi.DatabaseError` | دالة |
| `هاو_دي_بي_دبابي_كورسور` | `hawdb.dbapi.Cursor` | دالة |
| `هاو_دي_بي_دبابي_كورسور_أغلق` | `hawdb.dbapi.Cursor.close` | دالة |
| `هاو_دي_بي_دبابي_كورسور_سيتاوتبوتسيز` | `hawdb.dbapi.Cursor.setoutputsize` | دالة |
| `هاو_دي_بي_دبابي_كورسور_سيتينبوتسيزيس` | `hawdb.dbapi.Cursor.setinputsizes` | دالة |
| `هاو_دي_بي_دبابي_كورسور_فيتشال` | `hawdb.dbapi.Cursor.fetchall` | دالة |
| `هاو_دي_بي_دبابي_كورسور_فيتشماني` | `hawdb.dbapi.Cursor.fetchmany` | دالة |
| `هاو_دي_بي_دبابي_كورسور_فيتشون` | `hawdb.dbapi.Cursor.fetchone` | دالة |
| `هاو_دي_بي_دبابي_كورسور_يكسيكوت` | `hawdb.dbapi.Cursor.execute` | دالة |
| `هاو_دي_بي_دبابي_كورسور_يكسيكوتيماني` | `hawdb.dbapi.Cursor.executemany` | دالة |
| `هاو_دي_بي_دبابي_كونيكتيون` | `hawdb.dbapi.Connection` | دالة |
| `هاو_دي_بي_دبابي_كونيكتيون_أغلق` | `hawdb.dbapi.Connection.close` | دالة |
| `هاو_دي_بي_دبابي_كونيكتيون_رولباك` | `hawdb.dbapi.Connection.rollback` | دالة |
| `هاو_دي_بي_دبابي_كونيكتيون_كورسور` | `hawdb.dbapi.Connection.cursor` | دالة |
| `هاو_دي_بي_دبابي_كونيكتيون_كوميت` | `hawdb.dbapi.Connection.commit` | دالة |
| `هاو_دي_بي_دبابي_نوت_سوبورتيد_خطأ` | `hawdb.dbapi.NotSupportedError` | دالة |
| `هاو_دي_بي_دبابي_وارنينج` | `hawdb.dbapi.Warning` | دالة |
| `هاو_دي_بي_دبابي_وبيراتيونال_خطأ` | `hawdb.dbapi.OperationalError` | دالة |
| `هاو_دي_بي_دبابي_وقت_فروم_تيكس` | `hawdb.dbapi.TimeFromTicks` | دالة |
| `هاو_دي_بي_دبابي_ينتيجريتي_خطأ` | `hawdb.dbapi.IntegrityError` | دالة |
| `هاو_دي_بي_دبابي_ينتيرفاك_خطأ` | `hawdb.dbapi.InterfaceError` | دالة |
| `هاو_دي_بي_دبابي_ينتيرنال_خطأ` | `hawdb.dbapi.InternalError` | دالة |
| `هاو_دي_بي_ريتينيد_باتش` | `hawdb.RetainedBatch` | دالة |
| `هاو_دي_بي_ريتينيد_باتش_أغلق` | `hawdb.RetainedBatch.close` | دالة |
| `هاو_دي_بي_ريتينيد_باتش_ريتين` | `hawdb.RetainedBatch.retain` | دالة |
| `هاو_دي_بي_ريتينيد_باتش_سيليكتيون` | `hawdb.RetainedBatch.selection` | دالة |
| `هاو_دي_بي_ريتينيد_باتش_قيمة_انسخ` | `hawdb.RetainedBatch.value_copy` | دالة |
| `هاو_دي_بي_ريتينيد_باتش_كولومن` | `hawdb.RetainedBatch.column` | دالة |
| `هاو_دي_بي_ريتينيد_بوفير` | `hawdb.RetainedBuffer` | دالة |
| `هاو_دي_بي_ريتينيد_بوفير_أغلق` | `hawdb.RetainedBuffer.close` | دالة |
| `هاو_دي_بي_ريتينيد_بوفير_بروفينانك_انسخ` | `hawdb.RetainedBuffer.provenance_copy` | دالة |
| `هاو_دي_بي_ريتينيد_بوفير_ريتين` | `hawdb.RetainedBuffer.retain` | دالة |
| `هاو_دي_بي_ريتينيد_بوفير_سيليكتيون` | `hawdb.RetainedBuffer.selection` | دالة |
| `هاو_دي_بي_ريتينيد_بوفير_فاليديتي` | `hawdb.RetainedBuffer.validity` | دالة |
| `هاو_دي_بي_ريتينيد_خيارات` | `hawdb.RetainedOptions` | دالة |
| `هاو_دي_بي_ريتينيد_كورسور` | `hawdb.RetainedCursor` | دالة |
| `هاو_دي_بي_ريتينيد_كورسور_أغلق` | `hawdb.RetainedCursor.close` | دالة |
| `هاو_دي_بي_ريتينيد_كورسور_التالي_باتش` | `hawdb.RetainedCursor.next_batch` | دالة |
| `هاو_دي_بي_ريتينيد_كورسور_بروفيل_انسخ` | `hawdb.RetainedCursor.profile_copy` | دالة |
| `هاو_دي_بي_ريتينيد_كورسور_ستشيما_انسخ` | `hawdb.RetainedCursor.schema_copy` | دالة |
| `هاو_دي_بي_ريتينيد_نود_عرض` | `hawdb.RetainedNodeView` | دالة |
| `هاو_دي_بي_ريتينيد_نود_عرض_أغلق` | `hawdb.RetainedNodeView.close` | دالة |
| `هاو_دي_بي_ريتينيد_نود_عرض_ريتين` | `hawdb.RetainedNodeView.retain` | دالة |
| `هاو_دي_بي_ريتينيد_نود_عرض_سكالار_انسخ` | `hawdb.RetainedNodeView.scalar_copy` | دالة |
| `هاو_دي_بي_ريتينيد_نود_عرض_عنصر` | `hawdb.RetainedNodeView.item` | دالة |
| `هاو_دي_بي_ريتينيد_نود_عرض_فيلد` | `hawdb.RetainedNodeView.field` | دالة |
| `هاو_دي_بي_ريتينيد_نود_كورسور` | `hawdb.RetainedNodeCursor` | دالة |
| `هاو_دي_بي_ريتينيد_نود_كورسور_أغلق` | `hawdb.RetainedNodeCursor.close` | دالة |
| `هاو_دي_بي_ريتينيد_نود_كورسور_التالي_نود` | `hawdb.RetainedNodeCursor.next_node` | دالة |
| `هاو_دي_بي_كويري_كاونتيرس` | `hawdb.QueryCounters` | دالة |
| `هاو_دي_بي_كويري_كاونتيرس_يحتوي_وبداتيس` | `hawdb.QueryCounters.contains_updates` | دالة |
| `هاو_دي_بي_كويري_نتيجة` | `hawdb.QueryResult` | دالة |
| `هاو_دي_بي_كويري_نتيجة_إلى_ارو` | `hawdb.QueryResult.to_arrow` | دالة |
| `هاو_دي_بي_كويري_نتيجة_إلى_بانداس` | `hawdb.QueryResult.to_pandas` | دالة |
| `هاو_دي_بي_كويري_نتيجة_إلى_بولارس` | `hawdb.QueryResult.to_polars` | دالة |
| `هاو_دي_بي_كويري_نتيجة_فيتشال` | `hawdb.QueryResult.fetchall` | دالة |
| `هاو_دي_بي_كويري_نتيجة_فيتشماني` | `hawdb.QueryResult.fetchmany` | دالة |
| `هاو_دي_بي_كويري_نتيجة_فيتشماني_توبليس` | `hawdb.QueryResult.fetchmany_tuples` | دالة |
| `هاو_دي_بي_كويري_نتيجة_فيتشون` | `hawdb.QueryResult.fetchone` | دالة |
| `هاو_دي_بي_ماجيك_حمّل_يبيثون_يكستينسيون` | `hawdb.magic.load_ipython_extension` | دالة |
| `هاو_دي_بي_ماجيك_ريجيستير` | `hawdb.magic.register` | دالة |
| `هاو_دي_بي_ماجيك_سقل_سيل` | `hawdb.magic.sql_cell` | دالة |
| `هاو_دي_بي_ماجيك_سيفير_سيل` | `hawdb.magic.cypher_cell` | دالة |
| `هاو_دي_بي_ماجيك_سيفير_نتيجة` | `hawdb.magic.CypherResult` | دالة |
| `هاو_دي_بي_ماجيك_هاودب_سطر` | `hawdb.magic.hawdb_line` | دالة |
| `هاو_دي_بي_ماجيك_ونريجيستير` | `hawdb.magic.unregister` | دالة |
| `هاو_دي_بي_ماجيك_ونلود_يبيثون_يكستينسيون` | `hawdb.magic.unload_ipython_extension` | دالة |
