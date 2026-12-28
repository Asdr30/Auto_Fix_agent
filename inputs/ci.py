import ast, difflib, re, shutil, sys, tempfile
from pathlib import Path
from agent.coder import llm
from sandbox.e2b_runner import run_tests

MAX_ATTEMPTS = 3


def is_test_file(path):
    return "tests" in path.parts or path.name.startswith("test_") or path.name == "conftest.py"

def find_imported_modules(test_file):
    modules = set()
    for node in ast.walk(ast.parse(test_file.read_text(encoding="utf-8"))):
        if isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module)
        elif isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
    return modules

def is_imported(source_path, imported_modules):
    dotted_name = "." + ".".join(source_path.with_suffix("").parts)
    return any(dotted_name.endswith("." + module) for module in imported_modules)

def find_files_to_fix(repo_folder):
    all_files = [path.relative_to(repo_folder) for path in repo_folder.rglob("*.py")]
    source_files = [path for path in all_files if not is_test_file(path)]
    imported_modules = set()
    for test_path in filter(is_test_file, all_files):
        imported_modules |= find_imported_modules(repo_folder / test_path)
    imported_files = [path for path in source_files if is_imported(path, imported_modules)]
    return imported_files or source_files

def ask_llm_for_fix(file_path, current_code, test_log):
    prompt = (f"Tests fail. Fix {file_path} if needed. Don't hardcode test values. "
              f"Return only the full file.\nLog:\n{test_log}\nCode:\n{current_code}")
    reply = llm.invoke(prompt).text.strip()
    return re.sub(r"^```\w*\n|```$", "", reply).strip() + "\n"

def repair(working_folder, files_to_fix):
    test_result = run_tests(working_folder)
    for attempt in range(1, MAX_ATTEMPTS + 1):
        if test_result["passed"]:
            break
        for file_path in files_to_fix:
            full_path = working_folder / file_path
            current_code = full_path.read_text(encoding="utf-8")
            fixed_code = ask_llm_for_fix(file_path, current_code, test_result["log"])
            full_path.write_text(fixed_code, encoding="utf-8")
        test_result = run_tests(working_folder)
        print(f"Attempt {attempt}:", "passed" if test_result["passed"] else "failed")
    return test_result["passed"]

def print_changes(original_file, fixed_file, file_path):
    old_lines = original_file.read_text(encoding="utf-8").splitlines()
    new_lines = fixed_file.read_text(encoding="utf-8").splitlines()
    diff = difflib.unified_diff(old_lines, new_lines, str(file_path), str(file_path), lineterm="")
    print("\n".join(diff))

def main(repo_folder, should_save):
    has_tests = any(is_test_file(path) for path in repo_folder.rglob("*.py"))
    if not has_tests:
        sys.exit("No tests found. Add a test, or use file mode for a crashing script.")
    with tempfile.TemporaryDirectory() as temp_folder:
        working_folder = Path(shutil.copytree(repo_folder, Path(temp_folder) / "repo"))
        files_to_fix = find_files_to_fix(working_folder)
        all_tests_passed = repair(working_folder, files_to_fix)
        for file_path in files_to_fix:
            print_changes(repo_folder / file_path, working_folder / file_path, file_path)
            if all_tests_passed and should_save:
                shutil.copy(working_folder / file_path, repo_folder / file_path)
    if not all_tests_passed:
        sys.exit("FAILED")
    print("PASSED")

if __name__ == "__main__":
    main(Path(sys.argv[1]), "--write" in sys.argv)