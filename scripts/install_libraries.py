import os
import argparse
import subprocess
import sys

BASE_PATH = '/compiler-explorer'
LIB_PATH = 'libs'


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-n', '--name', required=True, help='Please provide a name for the library.')
    parser.add_argument('-u', '--url', required=True, help='Please provide a github url.')
    parser.add_argument('-v', '--versions', required=True, nargs='+', help='Please provide git tags for given library.')
    if sys.version_info < (3, 9):
        parser.add_argument('-i', '--install-lib', default=False, action='store_true', help='Will build and install the library')
    else:
        parser.add_argument('-i', '--install-lib', default=False, action=argparse.BooleanOptionalAction, help='Will build and install the library')
    return parser.parse_args()


if __name__ == '__main__':
    args = parse_args()
    print(f'{args.name} - {args.url} - {args.versions}')
    if not os.path.exists(BASE_PATH):
        os.mkdir(BASE_PATH)

    if not os.path.exists(f'{BASE_PATH}/{LIB_PATH}'):
        os.mkdir(f'{BASE_PATH}/{LIB_PATH}')

    WHOLE_LIB_PATH = f'{BASE_PATH}/{LIB_PATH}/{args.name}'
    if not os.path.exists(WHOLE_LIB_PATH):
        os.mkdir(WHOLE_LIB_PATH)

    git_repo = args.url
    if not git_repo.endswith('.git'):
        git_repo = f'{git_repo}.git'

    for version in args.versions:
        os.chdir(WHOLE_LIB_PATH)
        subprocess.run(['git', 'clone', '--single-branch', '--branch', f'{version}', f'{git_repo}', f'{version}'], check=True)
        if args.install_lib:
            version_path = f'{WHOLE_LIB_PATH}/{version}'
            os.makedirs(f'{version_path}/build', exist_ok=True)
            os.makedirs(f'{version_path}/lib', exist_ok=True)
            os.chdir(f'{version_path}/build')
            subprocess.run(['cmake', '-DCMAKE_POSITION_INDEPENDENT_CODE=TRUE', f'-DCMAKE_INSTALL_PREFIX={version_path}/lib', '-DCMAKE_BUILD_TYPE=Debug', '-DBUILD_TESTING=OFF', '-DBENCHMARK_ENABLE_TESTING=OFF', '-DBENCHMARK_ENABLE_GTEST_TESTS=OFF', '..'], check=True)
            subprocess.run(['make', 'install'], check=True)
            subprocess.run(['rm', '-rf', f'{version_path}/build'], check=True)
