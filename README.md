# JayHandwriting Font

A custom handwritten-style TrueType font created from hand-drawn character samples.

## Character Set

- **Uppercase:** A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
- **Lowercase:** a b c d e f g h i j k l m n o p q r s t u v w x y z
- **Digits:** 0 1 2 3 4 5 6 7 8 9
- **Punctuation:** . , ! ? - ' " ( ) : ;

## Files

- `JayHandwriting-Regular.ttf` - The font file (install this)
- `generate_font.py` - Python script used to generate the font

## Installation

1. **Windows:** Right-click `JayHandwriting-Regular.ttf` and select "Install"
2. **macOS:** Double-click the `.ttf` file and click "Install Font"
3. **Linux:** Copy the `.ttf` file to `~/.local/share/fonts/` and run `fc-cache -f`

## Regenerating

To regenerate the font (requires Python 3 and fonttools):

```bash
pip install fonttools
python generate_font.py
```

## License

Free for personal use. Designed by Jay Wang.
