import yaml
import os
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

BASE_DIR = Path(__file__).resolve().parent.parent


def main():
    """
    Execute all work for parsing and validating.
    """
    with open(BASE_DIR / 'config/configuration.yml', 'r') as stream:
        data_loaded = yaml.load(stream, Loader=yaml.Loader)

    file_loader = FileSystemLoader(str(BASE_DIR / 'template'))
    env = Environment(loader=file_loader)

    # generate Dockerfile
    template = env.get_template('Dockerfile.jinja2')
    output = template.render(gcc=data_loaded['compiler']['gcc'], clang=data_loaded['compiler']['clang'], libraries=data_loaded['libs'],
                             tools=data_loaded['tools'], compiler_explorer=data_loaded['compiler_explorer'])

    generated_dir = BASE_DIR / 'generated'
    if not generated_dir.exists():
        generated_dir.mkdir()
    with open(generated_dir / 'Dockerfile', 'w') as f:
        f.write(output)

    # generate cpp.properties
    template = env.get_template('cpp.properties.jinja2')
    output = template.render(gcc=data_loaded['compiler']['gcc'], clang=data_loaded['compiler']['clang'], libraries=data_loaded['libs'],
                             tools=data_loaded['tools'])

    if not generated_dir.exists():
        generated_dir.mkdir()
    with open(generated_dir / 'cpp.properties', 'w') as f:
        f.write(output)

    template = env.get_template('README.md.jinja2')
    output = template.render(compiler=data_loaded['compiler'], libraries=data_loaded['libs'], tools=data_loaded['tools'],
                             compiler_explorer=data_loaded['compiler_explorer'])

    with open(BASE_DIR / 'README.md', 'w') as f:
        f.write(output)


if __name__ == '__main__':
    main()
