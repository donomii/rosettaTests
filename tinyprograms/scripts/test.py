#!/usr/bin/env python3

import os
import shlex
import subprocess
import sys

import yaml

REPO_ROOT = "./"
NON_PROJECT_DIRS = [REPO_ROOT + r for r in [
    "site",
    "scripts",
]]

failed = False
matched_implementations = 0

def subdirs(path):
    for f in os.scandir(path):
        if f.is_dir():
            yield f.path


def run_test_file(project, test):
    global failed
    with open(project + "/_tests/" + test + ".stdout", encoding="utf-8", newline="") as e:
        expected = e.read().strip()
        
    run_steps = program['run']
    run_steps = run_steps if isinstance(run_steps, list) else [run_steps]

    for run_step in run_steps:
        try:
            command = run_step.format(PROGRAM=shlex.quote("../_tests/" + test))
            out = subprocess.check_output(command, shell=True, cwd=language).decode().strip()
        except Exception as e:
            print(e)
            failed = True
            continue
        if out != expected:
            print("[{}, {}]: Expected '{}', got '{}'.".format(project.split('/')[1], language.split('/')[-1], expected, out))
            failed = True


language_filter = None
project_filter = None
for i, arg in enumerate(sys.argv):
    if arg in ["--language", "-l"]:
        language_filter = sys.argv[i+1]

    if arg in ["--project", "-p"]:
        project_filter = sys.argv[i+1]
    
for project in subdirs(REPO_ROOT):
    p_name = project.split('/')[-1]
    if project_filter is not None and p_name.lower() != project_filter.lower():
        continue
    if project in NON_PROJECT_DIRS:
        continue

    for language in subdirs(REPO_ROOT + project):
        l_name = language.split('/')[-1]
        if language_filter is not None and l_name.lower() != language_filter.lower():
            continue

        if "_tests" in language:
            continue

        if not os.path.exists(language + "/program.yaml"):
            continue

        matched_implementations += 1
        with open(language + "/program.yaml", encoding="utf-8") as f:
            program = yaml.load(f, Loader=yaml.Loader)

            preparation_failed = False
            for step in program.get('prepare', []):
                res = subprocess.run(step, shell=True, cwd=language, capture_output=True)
                if res.returncode != 0:
                    print(res.stdout.decode())
                    print(res.stderr.decode())
                    failed = True
                    preparation_failed = True
                    break

            if preparation_failed:
                continue

            tests_found = 0
            if os.path.exists(project + "/_tests"):
                for test in os.listdir(project + "/_tests"):
                    if test.endswith('.stdout'):
                        continue

                    print("Running {} for {}".format(test, l_name))

                    tests_found += 1
                    run_test_file(project, test)
            elif os.path.exists(project + "/test_runner.py"):
                tests_found += 1
                print("Running {}/test_runner.py for {}".format(project, l_name))
                res = subprocess.run([os.path.abspath(project) + "/test_runner.py", program["run"]], cwd=language, capture_output=True)
                if res.returncode != 0:
                    print(res.stdout.decode())
                    print(res.stderr.decode())
                    failed = True

            if tests_found == 0:
                print("No tests found for {}/{}.".format(p_name, l_name))
                failed = True


if matched_implementations == 0:
    print("No implementations matched the requested project and language filters.")
    failed = True

if failed:
    print("Tests failed.")
    exit(1)
else:
    print("All tests succeeded.")
