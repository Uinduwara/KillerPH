from email import policy
from email.parser import Parser


def parse_email(raw_email: str) -> dict:
    message = Parser(policy=policy.default).parsestr(raw_email)

    body_part = message.get_body(
        preferencelist=("plain", "html")
    )

    body = body_part.get_content() if body_part else ""

    return {
        "from": message.get("From", ""),
        "to": message.get("To", ""),
        "reply_to": message.get("Reply-To", ""),
        "subject": message.get("Subject", ""),
        "date": message.get("Date", ""),
        "return_path": message.get("Return-Path", ""),
        "authentication_results": message.get_all(
            "Authentication-Results", []
        ),
        "body": body
    }