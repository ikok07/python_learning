def main():
    try:
        file = open("a_file.txt")
        file.read()
    except FileNotFoundError:
        with open("a_file.txt", "w") as file:
            pass
        print("Failed")
    else:
        print("Not failed")
    finally:
        file.close()
        print("Failed or not failed")

if __name__ == "__main__":
    main()