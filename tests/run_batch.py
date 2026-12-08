"""Owner: Paen."""

import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenarios", nargs="+")
    parser.add_argument("--seeds", type=int)
    parser.add_argument("--modes", nargs="+")
    parser.parse_args()
    raise NotImplementedError


if __name__ == "__main__":
    main()
