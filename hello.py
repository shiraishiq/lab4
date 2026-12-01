import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--group-only", action="store_true", help="Вивести лише групу")
args = parser.parse_args()

if args.group_only:
    print("F3")
else:
    print("Привіт! Мене звати Артем Сиргі, я з групи F3.")
