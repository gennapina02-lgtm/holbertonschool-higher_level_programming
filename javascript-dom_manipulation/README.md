Project: JavaScript DOM Manipulation
This project contains JavaScript exercises focused on DOM manipulation.
Tasks:
0. Color Me
This file uses document.querySelector() to select
the HTML header element and changes its text color to red (#FF0000).
File: 1-script.js
Uses document.querySelector() and addEventListener() to detect when the user clicks on the element with the ID red_header. When its clicked the header text color changes to red (#FF0000).
File: 2-script.js
Uses document.querySelector() to select the element with the ID red_header and addEventListener() to detect clicks. When the user clicks the element, classList.add('red') adds the CSS class red to the HTML header element, changing its text color to red (#FF0000).
File: 3-script.js
Uses document.querySelector() and addEventListener() to detect clicks on the element with ID toggle_header.
When its clicked the script toggles the header CSS class between red and green using classList.contains(), classList.remove(), and classList.add().
The header always has exactly one of these two classes.
File: 4-script.js
Uses document.querySelector() and addEventListener() to detect clicks on the element with ID add_item.
When clicked, the script creates a new element containing the text Item using document.createElement() and textContent.
The new list item is appended to the <ul> element with the class my_list using appendChild().
File: 5-script.js
Uses document.querySelector() and addEventListener() to detect clicks on the element with ID update_header.
When clicked, the script updates the text content of the HTML header element to New Header!!! using the textContent property.
File: 6-script.js
Uses the JavaScript Fetch API to retrieve character information from the Star Wars API (SWAPI).
The script uses Promises with .then() to convert the API response into JSON and retrieve the character's name.
The character's name is displayed inside the HTML element with ID character using the textContent property.
The .catch() method handles errors if the API request fails.
File: 7-script.js
Uses the JavaScript Fetch API to retrieve all Star Wars movies from the SWAPI API.
The script uses Promises with .then() to convert the API response into JSON.
It loops through the results array using forEach(), creates a new element for each movie, and displays the movie title inside the HTML <ul> element with ID list_movies.
The .catch() method handles errors if the API request fails.
File: 8-script.js
Uses the JavaScript Fetch API to retrieve the French translation of "hello" from the HelloSalut API.
The script uses DOMContentLoaded to ensure the HTML document is fully parsed before accessing the element with ID hello.
Promises (.then()) are used to convert the API response into JSON and retrieve the hello value.
The translated greeting is displayed using the textContent property. The .catch() method handles request errors.