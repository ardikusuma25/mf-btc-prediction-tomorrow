# Bitcoin Prediction Price Tomorrow: one definite forecast for the
# close of the day after entries close, with its reasoning.
#
# Built from live prices checked across OKX, CoinGecko and Kraken on
# 2026-12-05 at 16:4x WIB: BTC $44,527-$44,626, 24h range
# $41,540-$52,750, still about -12% on the day after the capitulation
# flush, with the bounce stalling under the $45,500 ceiling.
import os

ENTRY = (
    "BTC closes tomorrow at $44,200. Today's capitulation flushed it to $41,540 and the "
    "bounce has now stalled twice under $45,500 with the day still down 12% - a tired "
    "bounce, not a reversal. Wrong only if it closes above $46,500, which would prove "
    "the ceiling broken."
)

LIMIT = 280


def build_text():
    text = ENTRY
    if len(text) > LIMIT:
        text = text[:LIMIT].rstrip()
        if " " in text:
            text = text[:text.rfind(" ")].rstrip()
    return text


def main():
    text = build_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
