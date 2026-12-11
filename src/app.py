def get_version() -> str:
    with open("VERSION", "r", encoding="utf-8") as f:
        return f.read().strip()


def main() -> None:
    print(f"yshev package running, version {get_version()}")


if __name__ == "__main__":
    main()