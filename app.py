from data_store import init_storage, save_record, get_all_records

def main():
    init_storage()
    print("=== Simple Python Data Store ===")

    while True:
        print("\nOptions:")
        print("1. Add Record")
        print("2. View Records")
        print("3. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            record = input("Enter data to store: ").strip()
            save_record(record)
            print("✅ Record saved successfully.")
        elif choice == "2":
            records = get_all_records()
            if records:
                print("\nStored Records:")
                for idx, rec in enumerate(records, start=1):
                    print(f"{idx}. {rec}")
            else:
                print("No records found.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()

