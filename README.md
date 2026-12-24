# Daily Quote - A new quote every day

This is a simple app made with python and pygame that gives you a new quote every day from the worlds greatest minds. The app utilizes the ZenQuotes api (https://zenquotes.io).

## Features

- Daily quotes
- Randomized colors that change every launch
- Color gradients for text
- Noframe design with custom closing UI

## Installation

Clone this repository.

Python 3.14.4 is recommended but newer versions should work the same.

Requires packages (pip 25.1.1):
```bash
- DateTime 6.0
- pygame-ce 2.5.8
- Cython 3.3.2
- dynamic-font 1.2.4.1
- requests 2.34.2
```

## How to use

After installing, run using python. The UI is simple, but make sure you are connected to the internet. Note that the API only supports a limited amount of requests within a timeframe. Keep this in mind if building on this project. During regular usage reaching usage limits is uncommon. API link: (https://zenquotes.io/api/today).

Optionally, turn the project into an executable using pyinstaller to make startup easier.

You could also make your OS launch the project upom startup of your machine.

## Authors

- [@Alexander Tosic](https://www.github.com/alexandertosic)
