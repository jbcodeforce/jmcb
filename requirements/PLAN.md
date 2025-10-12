# Bridge Tutorial and Training Web Application and Data Preparation

## Prepare knowledge corpus

* Able to parse pdf or picture format to extract information 
* Translate from French to English
* Generate md file for text
* Yaml file for bidding and for deal
* Yaml for the solution to go over the 13 tricks

This preparation layer is in python. pdf sources are kept for reference

## Web Application

### Technology

* Web page in vue-app and Tailwind CSS for styling
* Backend FastAPI for API endpoints and serving static data
* API includes exposing different lessons / problems by categories
* Support user interaction for the next bid when lessons are about bidding or next play on card play. The response is the other play next bids until the player as to do his next action or the other players cards.
* Card and table are graphics and use can select cards to play, or undo his selection
* Bids are also represented as card with the bid level.

### Load Problem Data: 

The application must load the problem statement and the deal data from the generated .md and .yaml files (or from the FastAPI backend endpoints).

Display Problem: Present the Markdown text clearly, including the initial situation and the specific question posed to the defender (West).

Display Deal Layout: Render a clear, standard Bridge table layout showing the four hands (N, E, S, W) using card symbols (♠,♡,♢,♣).

User Interaction (Action): Provide a mechanism (buttons/input) for the user to select the card they would play as West at the critical moment (♣ turn).

Reveal Mechanism (Principle): After the user plays their card, or on a separate click, reveal the correct play, the reason, and the core defensive PRINCIPLE.

### Playing area layout

* Use clear card symbols, a clean background (like a green bridge table felt), and rounded corners on all elements.
* Use Tailwind CSS to ensure a beautiful and functional layout on both mobile and desktop.
* Left Panel (Problem Description): Displays the content from bridge_problem_22.md.
* Right Panel (Bridge Table): Displays the hands for N, E, S, and W.
* Header the problem title
* footer include navigation to next or previous problem in the current category
* Table Area: A visually central area with four quadrants for the hands (N at top, S at bottom, E/W on sides).
* Principle Reveal: A collapsible section or modal that shows the PRINCIPLE after the user makes an attempt.
