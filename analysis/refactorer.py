import autopep8
import rope.base.project
from rope.refactor.inline import create_inline
from rope.refactor.extract import ExtractMethod

def apply_autopep8(code_text: str) -> str:
    """Format code to PEP8."""
    return autopep8.fix_code(code_text)

def refactor_extract_method(project_root: str, file_path: str, start_offset: int, end_offset: int, method_name: str):
    """Extract code block into a new method using Rope."""
    proj = rope.base.project.Project(project_root)
    resource = proj.get_file(file_path)
    extractor = ExtractMethod(proj, resource, start_offset, end_offset)
    changes = extractor.get_changes(method_name)
    proj.do(changes)
    proj.close()
