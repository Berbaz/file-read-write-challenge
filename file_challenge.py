def main():
    input_file = input("Enter the name of the file to read: ")

    try:
        # Read file lines
        with open(input_file, "r") as f:
            lines = f.readlines()

        # Modify: add line numbers
        modified_content = ""
        for i, line in enumerate(lines, start=1):
            modified_content += f"{i}: {line}"

        # Write to new file
        output_file = "modified_" + input_file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"Success! Modified file with line numbers saved as {output_file}")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
