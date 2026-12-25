from pathlib import Path
import unittest

from tests.test_support import TEST_DATA_DIR  # noqa: F401 - isolate before OSPy imports
from ospy.helpers import get_help_files, gfm_str_to_html, get_help_file


ROOT = Path(__file__).resolve().parents[1]


class HelpDocumentationTests(unittest.TestCase):
    def test_mcp_help_renders_real_document_with_literal_dollar_signs(self):
        index = next(index for index, item in enumerate(get_help_files())
                     if len(item) > 2 and Path(item[2]).name == 'MCP_Server.md')
        rendered = str(get_help_file(index))
        self.assertIn('connecting AI clients', rendered)
        self.assertIn('$env:OSPY_MCP_TOKEN', rendered)
        self.assertIn('$http_authorization', rendered)
        self.assertIn('^/mcp(?:/.*)?$', rendered)

    def test_markdown_is_never_executed_as_template_code(self):
        rendered = gfm_str_to_html('```sh\n$env:EXAMPLE = 1\n$(1 + 2)\n```\n\n$undefined_variable')
        self.assertIn('$(1 + 2)', rendered)
        self.assertIn('$undefined_variable', rendered)


    def test_help_templates_offer_current_article_pdf_export(self):
        for template_name in ('help.html', 'help_user.html'):
            content = (ROOT / 'ospy' / 'templates' / template_name).read_text(
                encoding='utf-8'
            )
            self.assertIn('id="helpPdfExport"', content)
            self.assertIn("_('Export help to PDF')", content)

        print_template = ROOT / 'ospy' / 'templates' / 'help_print.html'
        self.assertTrue(print_template.is_file())
        self.assertIn('$:rendered', print_template.read_text(encoding='utf-8'))
        script = (ROOT / 'static' / 'scripts' / 'help.js').read_text(encoding='utf-8')
        self.assertIn('window.location.hash', script)
        self.assertIn("'/help?pdf='", script)

    def test_all_interface_guides_list_mcp_and_explain_runtime_migration(self):
        guides = sorted((ROOT / 'ospy/docs').glob('Web Interface Guide - *.md'))
        self.assertEqual(len(guides), 7)
        self.assertTrue((ROOT / 'ospy/docs/MCP_Server.md').is_file())
        for guide in guides:
            with self.subTest(guide=guide.name):
                content = guide.read_text(encoding='utf-8')
                self.assertIn('* [MCP Server](MCP_Server.md)', content)
                self.assertIn('Prepare or repair the existing OSPy virtual environment', content)

    def test_automated_test_guide_is_listed_in_help(self):
        expected = Path("tests") / "README.md"
        documents = [
            Path(item[2])
            for item in get_help_files()
            if len(item) > 2
        ]
        self.assertIn(expected, documents)
        self.assertTrue((ROOT / expected).is_file())


if __name__ == "__main__":
    unittest.main()
