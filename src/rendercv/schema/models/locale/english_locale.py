import functools
from typing import Annotated, Literal

import annotated_types as at
import pydantic

from ..base import BaseModelWithoutExtraKeys


class Phrases(BaseModelWithoutExtraKeys):
    degree_with_area: str = pydantic.Field(
        default="DEGREE in AREA",
        description=(
            "Template for combining degree and area in education entries."
            " Available placeholders: DEGREE, AREA."
            " The default value is `DEGREE in AREA`."
        ),
    )


class MarkdownHeader(BaseModelWithoutExtraKeys):
    title: str = pydantic.Field(
        default="NAME's CV",
        description=(
            "Title of the Markdown file. Available placeholders: NAME. The default"
            " value is `NAME's CV`."
        ),
    )
    phone: str = pydantic.Field(
        default="Phone",
        description="Label of the phone number. The default value is `Phone`.",
    )
    email: str = pydantic.Field(
        default="Email",
        description="Label of the email address. The default value is `Email`.",
    )
    location: str = pydantic.Field(
        default="Location",
        description="Label of the location. The default value is `Location`.",
    )
    website: str = pydantic.Field(
        default="Website",
        description="Label of the website. The default value is `Website`.",
    )


class EnglishLocale(BaseModelWithoutExtraKeys):
    language: Literal["english"] = pydantic.Field(
        default="english",
        description="The language for your CV. The default value is `english`.",
    )
    last_updated: str = pydantic.Field(
        default="Last updated in",
        description=(
            'Translation of "Last updated in". The default value is `Last updated in`.'
        ),
    )
    month: str = pydantic.Field(
        default="month",
        description='Translation of "month" (singular). The default value is `month`.',
    )
    months: str = pydantic.Field(
        default="months",
        description='Translation of "months" (plural). The default value is `months`.',
    )
    months_few: str = pydantic.Field(
        default="months",
        description=(
            'Form of "months" after 2, 3, 4, 22, etc. Only used in Russian. The default'
            " value is `months`."
        ),
    )
    year: str = pydantic.Field(
        default="year",
        description='Translation of "year" (singular). The default value is `year`.',
    )
    years: str = pydantic.Field(
        default="years",
        description='Translation of "years" (plural). The default value is `years`.',
    )
    years_few: str = pydantic.Field(
        default="years",
        description=(
            'Form of "years" after 2, 3, 4, 22, etc. Only used in Russian. The default'
            " value is `years`."
        ),
    )
    present: str = pydantic.Field(
        default="present",
        description=(
            'Translation of "present" for ongoing dates. The default value is'
            " `present`."
        ),
    )
    phrases: Phrases = pydantic.Field(
        default_factory=Phrases,
        description="Locale-specific phrases used in entry templates as placeholders.",
    )
    markdown_header: MarkdownHeader = pydantic.Field(
        default_factory=MarkdownHeader,
        description="Title and contact labels at the top of the Markdown file.",
    )
    # From https://web.library.yale.edu/cataloging/months
    month_abbreviations: Annotated[list[str], at.Len(min_length=12, max_length=12)] = (
        pydantic.Field(
            default=[
                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "June",
                "July",
                "Aug",
                "Sept",
                "Oct",
                "Nov",
                "Dec",
            ],
            description="Month abbreviations (Jan-Dec).",
        )
    )
    month_names: Annotated[list[str], at.Len(min_length=12, max_length=12)] = (
        pydantic.Field(
            default=[
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December",
            ],
            description="Full month names (January-December).",
        )
    )

    @functools.cached_property
    def language_iso_639_1(self) -> str:
        """Get ISO 639-1 two-letter language code for locale.

        Why:
            Typst's text element requires ISO 639-1/2/3 language codes for the
            lang parameter. This enables proper hyphenation, smart quotes, and
            accessibility (screen readers use it for voice selection).

        Returns:
            Two-letter ISO 639-1 language code for Typst.
        """
        return {
            "english": "en",
            "russian": "ru",
        }[self.language]

    @functools.cached_property
    def flag_emoji(self) -> str:
        """Get flag emoji for the locale's primary country.

        Why:
            Flag emojis are displayed next to locale names in the UI. Deriving
            flags here keeps the mapping in one place alongside the ISO language
            codes.

        Returns:
            Flag emoji string (e.g., "🇬🇧" for English).
        """
        country = {
            "english": "GB",
            "russian": "RU",
        }[self.language]
        return "".join(chr(0x1F1E6 + ord(c) - ord("A")) for c in country)

    @functools.cached_property
    def is_rtl(self) -> bool:
        """Check if language uses right-to-left text direction.

        Returns:
            True if language is RTL. None of the built-in languages are.
        """
        rtl_languages: set[str] = set()
        return self.language in rtl_languages
