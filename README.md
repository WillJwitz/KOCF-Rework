Basic Flask backend to retrieve recording entries from the KOCF website.
Each GET request to /api/audio will return a json of audio entries and all provided recording 'qualities'.
I haven't scrubbed any of the data so there is some fluff that doesn't mean much (Categories are just numbers etc.)
I will work on figuring out the category stuff and also make the endpoint a little more useful,
(iterative GET functions or other tools if needed).
