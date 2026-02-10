from services.search_service import SearchService

def handle_search(args):
    mode = "contains" if args.contains else "equals"
    
    try:
        results = SearchService.search(
            table=args.table, 
            field=args.field, 
            value=args.value, 
            mode=mode
        )
    except ValueError as e:
        print(f"Error: {e}")
        return

    if not results:
        print("No results found.")
        return

    for result in results:
        print(result)