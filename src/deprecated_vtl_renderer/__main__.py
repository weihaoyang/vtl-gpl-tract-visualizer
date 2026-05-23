from .server import deprecation_error


def main() -> None:
    raise SystemExit(deprecation_error())


if __name__ == "__main__":
    main()
