VirtualWorks Full Stack Development internship
Task 5: Team Availability Tracker
============================================================

A starter project with sample members, an API contract, a checker script, a failure-testing
guide, a phone checklist and a diagram of the save flow.

WHAT IS INSIDE
--------------
- README_template.md
    A README to fill, with the API table and places for the desktop and phone screenshots.
- api_contract.md
    GET /members and PATCH /members/<id>: the body, the replies and the status codes (200,
    400, 404).
- check_members.py
    Tests your running server: the list, a toggle that is saved, wrong bodies refused with
    400, and 404 for an unknown member.
- confirmed_update.png
    The order of events when a toggle is clicked: pending, saved or failed, and switching
    back on failure.
- failure_testing.md
    Three ways to make a save fail on purpose (FAIL_PATCH=1, DevTools offline, stopping the
    server) and what the page must do each time.
- mobile_checklist.md
    Making the card grid work on a phone, and how to test it in DevTools.
- starter/
    A Flask starter that loads 8 fictional members from members.json on the first run, with
    the routes to complete, a FAIL_PATCH switch for testing failures, and the page.

USEFUL LINKS
------------
- MDN: Using the Fetch API: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
- MDN: CSS grid layout: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout

HOW TO USE THESE FILES
----------------------
1. Complete the routes in starter/app.py, then the cards and the toggle in static/app.js.
2. Run your server and then: python check_members.py
3. Test the failure path with failure_testing.md (start the server with FAIL_PATCH=1).
4. Check the layout on a phone screen (mobile_checklist.md), then fill the README.

GOOD TO KNOW
------------
- The checker switches one member's availability and then switches it back.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
