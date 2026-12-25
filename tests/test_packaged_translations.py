"""Current packaged catalogs must cover the template and preserve formatting."""
from collections import Counter
import gettext
from pathlib import Path
import re
import unittest
from ospy.translation_status import _catalog_entries

ROOT = Path(__file__).resolve().parents[1] / 'i18n'
LOCALES = ('en_US', 'cs_CZ', 'sk_SK', 'de_DE', 'pl_PL', 'ru_RU', 'sr_RS')
FORMAT = re.compile(r'\{(?:\d+|[A-Za-z_]\w*(?:\.[A-Za-z_]\w*|\[\w+\])*)?(?:![rsa])?(?::[^{}]*)?\}')


class PackagedTranslationTests(unittest.TestCase):
    def test_every_language_has_complete_non_fuzzy_source_catalog(self):
        expected = set(_catalog_entries(ROOT / 'ospy_messages.pot'))
        for locale in LOCALES:
            with self.subTest(locale=locale):
                entries = _catalog_entries(ROOT / locale / 'LC_MESSAGES/ospy_messages.po')
                self.assertEqual(set(entries), expected)
                self.assertFalse([key for key, value in entries.items() if not value['translated'] or value['fuzzy']])

    def test_compiled_catalogs_cover_the_template_and_preserve_fields(self):
        expected = set(_catalog_entries(ROOT / 'ospy_messages.pot'))
        for locale in LOCALES:
            with self.subTest(locale=locale):
                with (ROOT / locale / 'LC_MESSAGES/ospy_messages.mo').open('rb') as stream:
                    catalog = gettext.GNUTranslations(stream)._catalog
                self.assertEqual(set(catalog) - {''}, expected)
                for source in expected:
                    translated = catalog[source]
                    self.assertTrue(translated.strip(), (locale, source))
                    self.assertEqual(Counter(FORMAT.findall(source)), Counter(FORMAT.findall(translated)), (locale, source))
                    self.assertNotRegex(translated, r'[⟬⟭⟦⟧]')


if __name__ == '__main__':
    unittest.main()
