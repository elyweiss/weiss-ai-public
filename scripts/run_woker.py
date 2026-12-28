import argparse
import json
import os


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--job-id", required=True)
    parser.add_argument("--payload", required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    with open(args.payload, "r", encoding="utf-8") as f:
        spec = json.load(f)

    # Paramètres lus sans jamais afficher prompt / références dans les logs
    _model = spec.get("model", "default")
    _prompt = spec["prompt"]
    _width = int(spec.get("width", 1024))
    _height = int(spec.get("height", 1024))
    _steps = int(spec.get("steps", 4))

    os.makedirs(args.out_dir, exist_ok=True)
    output_path = os.path.join(args.out_dir, "result.png")

    # TODO: brancher ici l'inférence GPU locale vers output_path
    _ = (_model, _prompt, _width, _height, _steps, output_path)

    print(f"status=ok job_id={args.job_id}")


if __name__ == "__main__":
    main()
