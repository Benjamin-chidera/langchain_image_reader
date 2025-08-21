# LangChain Image Reader

A utility package for integrating image reading capabilities with [LangChain](https://github.com/langchain-ai/langchain) workflows. This project is designed to make it easy to extract and process text or data from images, enabling seamless integration of OCR/image understanding into your language model pipelines.

## Features

- **OCR Integration:** Easily extract text from images using popular OCR libraries.
- **LangChain Compatibility:** Plug-and-play modules for LangChain agents and chains.
- **Customizable Pipelines:** Supports custom preprocessing, filtering, and postprocessing.
- **Batch Processing:** Efficiently handle multiple images in a single workflow.
- **Extensible:** Add your own image readers or processing functions.

## Installation

```bash
pip install git+https://github.com/Benjamin-chidera/langchain_image_reader.git
```

Or clone the repository:

```bash
git clone https://github.com/Benjamin-chidera/langchain_image_reader.git
cd langchain_image_reader
pip install .
```

## Usage

### Basic Example

```python
from langchain_image_reader import ImageReader

reader = ImageReader()
result = reader.read("path/to/image.png")
print(result["text"])
```

### Integrating with LangChain

```python
from langchain.agents import Agent
from langchain_image_reader import ImageReaderTool

agent = Agent(
    tools=[ImageReaderTool()],
    ...
)
```

## Requirements

- Python 3.7+
- [LangChain](https://github.com/langchain-ai/langchain)
- [pytesseract](https://github.com/madmaze/pytesseract) or another OCR backend
- Pillow

See `requirements.txt` for a full list.

## API Reference

### `ImageReader`

- `read(image_path: str) -> dict`: Reads the image and returns the extracted data.

### `ImageReaderTool`

- LangChain tool wrapper for image reading.

## Contributing

Contributions are welcome! Please open issues or submit pull requests for features, bug fixes, or documentation improvements.

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/fooBar`)
3. Commit your changes (`git commit -am 'Add some fooBar'`)
4. Push to the branch (`git push origin feature/fooBar`)
5. Create a new Pull Request

## License

This project is licensed under the MIT License.

## Acknowledgements

- [LangChain](
