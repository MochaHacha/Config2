
import argparse
import os
import sys
from urllib.parse import urlparse

def validate_args(args):
    errors = []

    #Имя пакета
    if not args.package_name:
        errors.append(" Не указано имя пакета (--package-name)")

    #uRL
    if not args.repo:
        errors.append(" Не указан URL-адрес или путь к репозиторию (--repo)")
    else:
        parsed = urlparse(args.repo)
        if not (parsed.scheme and parsed.netloc) and not os.path.exists(args.repo):
            errors.append(f" Репозиторий '{args.repo}' не существует или не является URL")

    #Режим работы
    if args.mode not in ["local", "remote"]:
        errors.append(" Неверный режим (--mode): допустимо 'local' или 'remote'")

    #Версия пакета
    if args.version and not all(c.isdigit() or c == '.' for c in args.version):
        errors.append(" Неверный формат версии (--version), пример: 1.0.0")

    #Имя файла
    if not args.output:
        errors.append("Не указано имя выходного файла (--output)")
    elif not args.output.endswith((".png", ".svg", ".jpg", ".txt")):
        errors.append("Расширение выходного файла должно быть .png, .svg, .jpg или .txt")

    #Режим ASCII-вывода
    if args.ascii and args.ascii not in ["on", "off"]:
        errors.append("Параметр --ascii может быть только 'on' или 'off'")

    #Глубина анализа
    if args.depth is not None and (args.depth < 1 or args.depth > 10):
        errors.append("Максимальная глубина (--depth) должна быть от 1 до 10")

    #Фильтрация пакетов
    if args.filter and len(args.filter) < 2:
        errors.append("Фильтр (--filter) должен содержать хотя бы 2 символа")

    if errors:
        print("\n".join(errors))
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        
    )
    #Создвние парсера рагументов
    parser.add_argument("--package-name", type=str, help="Имя анализируемого пакета")
    parser.add_argument("--repo", type=str, help="URL или путь к тестовому репозиторию")
    parser.add_argument("--mode", type=str, choices=["local", "remote"], help="Режим работы: local или remote")
    parser.add_argument("--version", type=str, help="Версия пакета (например, 1.0.0)")
    parser.add_argument("--output", type=str, help="Имя сгенерированного файла")
    parser.add_argument("--ascii", type=str, choices=["on", "off"], help="Вывод зависимостей в ASCII-дереве")
    parser.add_argument("--depth", type=int, help="Максимальная глубина анализа зависимостей (1–10)")
    parser.add_argument("--filter", type=str, help="Подстрока для фильтрации пакетов")

    args = parser.parse_args()
    validate_args(args)

    print("Все параметры получены успешно:")
    for key, value in vars(args).items():
        print(f"{key:15}: {value}")


if __name__ == "__main__":
    main()

#python Untitled-1.py --package-name Qoss  --repo https://cmekmfmkdmkvdkmfv --mode remote --version 1.2.0 --output graph.png --ascii on --depth 3 --filter core

