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