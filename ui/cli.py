# ui/cli.py
from mcp.tool import MCPDataDiscoveryTool

def run_cli():
    print("\n" + "═" * 70)
    print("DATA DISCOVERY TOOL")
    print("═" * 70)
    print("Поиск по таблицам | колонкам | содержимому строк")
    print("Источники: sqlite_main + csv_sales\n")

    tool = MCPDataDiscoveryTool()

    print("Индексируем источники...")
    for source_id in tool.listSources():
        result = tool.indexSource(source_id)
        print(f"  {source_id} → {result.get('tables_indexed', 0)} таблиц")

    print("\nГотово! Вводите запрос (или 'help')\n")

    while True:
        try:
            query = input("Поисковый запрос: ").strip()

            if query.lower() == "exit":
                print("До свидания!")
                break

            if query.lower() == "help":
                print("\nКоманды: exit, help, list, schema <source> <table>")
                continue

            if query.lower() == "list":
                print("\nСПИСОК ИСТОЧНИКОВ И ТАБЛИЦ:\n")
                for source_id in tool.listSources():
                    connector = tool.connectors[source_id]
                    tables = connector.list_tables()
                    table_count = len(tables)
                    
                    print(f"{source_id}  ({table_count} таблиц)")
                    if table_count > 0:
                        for table in tables:
                            print(f"   - {table}")
                    else:
                        print("(таблиц нет)")
                print()
                continue

            if query.lower().startswith("schema "):
                parts = query.split()
                if len(parts) >= 3:
                    source, table = parts[1], parts[2]
                    schema = tool.getSchema(source, table)
                    print(f"\nСхема таблицы {table} ({source})")
                    print("Колонки:", ", ".join(schema["columns"]))
                    print(f"Строк всего: {schema.get('row_count', 0)}")
                    print("Примеры:", schema.get("sample_rows", []))
                else:
                    print("Использование: schema <source> <table>")
                continue

            if not query:
                continue

            results = tool.search(query)

            if not results:
                print("Ничего не найдено\n")
                continue

            print(f"\nНайдено {len(results)} совпадений:\n")
            for i, r in enumerate(results, 1):
                print(f"{i:2d}. [{r['source']}]  Таблица: {r['table']}")
                print(f"     Тип: {r['match_type']} -> {r['matched_value']}")

                if r.get("matched_rows"):
                    print(f"Строки с совпадением:")
                    for row in r["matched_rows"]:
                        print(f"     -> {row}")
                print("─" * 70)

        except KeyboardInterrupt:
            print("\n\nКонец")
            break
        except Exception as e:
            print(f"Ошибка: {e}")