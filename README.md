# Portfolio v2.0

This is where I house the codebase of my new portfolio, built using Svelte, TypeScript, and Vite. I have explained everything about myself on the portfolio, so I'm going to explain some technical details here.

Currently hosted at [daryldao.com](https://daryldao.com)!

## Why?

My [previous portfolio](https://dgouilard5.wordpress.com) built using Wordpress website editor sucked and looked super outdated. It was also restricted in terms of what I was able to build using the Wordpress editor.

I wanted to build something that feels personal to myself, reflecting my current taste and the hobbies and things that I'm currently into. The previous portfolio did show a bit of it, but I think it didn't do that good of a job. A new life chapter demands new changes, and I think my own portfolio is a good place to start that new life chapter.

**Approach**:

- Not following the conventional layout of a portfolio. If I wanted that, I could have used AI to vibe code my portfolio and it would come out with one that is used by most people.
- I want something unique and is connected to me. That means something that I use everyday or I am very familiar with.
- Every decision I make while building this portfolio needs to have a justification behind it.

## What does it look like?

**Theme**:

- Cyberpunk/Tokyo Night inspired, including the colour palette of enkia's Tokyo Night theme for Visual Studio Code/Code - OSS.

**Layout**:

- Mimicking my CachyOS/Hyprland desktop layout.
- Grid layout with components filling the screen in an organised way.
- Looks similar to a dashboard layout but I swear it's not a dashboard.
- Page transition horizontally thanks to Svelte's transition library.

**Home page**:

- Full screen grid, divided into two vertical sections (60-40 ratio).
- Left side: 'Hero' section of the page.
  - Text carousel of 'hello' in languages that I can speak (English, Vietnamese, German). Basically my solution to my own question: _How can I show the languages that I can speak without being obnoxious and not having to translate the entire portfolio yet?_
  - A showcase grid showing projects related to 4 categories/occupations (football analyst, data scientist, software/web dev, graphic designer).
  - Originally wanted to have GIFs played on the top two slots, but decided to revert back to static images to accommodate use cases where users have slow connections and the loading speed of GIFs is like a turtle walking. Moved back up to one GIF for now because I accidentally deleted one image during the process of cleaning up my Wordpress media library.
- Right side: Mimicking my Substack's blog layout while also displaying the last 5 articles published by me. This is automatically done using [`substack_updater.py`](./src/scripts/substack_updater.py), which uses Substack's API to fetch and check the last articles published on my blog.

**Nav bar**:

- Simple layout, placed at the centre of the page's Header component.
- Mimicking Hyprland's Workspace widget to switch between workspaces.
- Highlighting active page by using a different colour to the rest of the nav buttons.
- No burger menu used on smaller screens because that has been milked to infinity.

**Header**:

- Also simple layout, mimicking the header I'm using on Hyprland.
- My name is displayed on the left, linking back to the home page.
- Socials bar is collapsible, only shows the CV button initially, shows all when hovered on.

**Work page**:

- Shows all past experiences using an F1 starting grid layout.
  - I didn't want to use the normal timeline layout, that's too conventional and requires the full height on smaller screens, which didn't fit the layout that I use.
  - Then went and stuck with a timeline/Gantt chart layout for the longest of time...until the testing phase. Mentioned in issue #5, but this layout left too much unused space while also took up a bit much of horizontal space on smaller screens. Also the scrolling for this graph was a bit inconvenient. It looked nice, but didn't work practically.
  - F1 starting grid makes more sense in terms of compactness and works on both bigger and smaller screens, while still retains the uniqueness of what I want to do.
- Other half of the screen shows an attribute polygon and a skills breakdown using stars, clearly inspired by Football Manager's player overview page.
  - Interactive radar chart where each attributes can be clicked on, which changes the category and skills being displayed in the section below the radar chart.

**Showcase page**:

- Was changed from **Work** to **Projects** and renamed **Showcase**.
- Showcase home page: 4 categories (football analysis, data science, software/web dev, graphic design) + blogging covers the full screen, displayed as grids, with an example image as the background + transparent background + text on top.
  - Basically a copy of the showcase grid on home page.
  - When clicked, navigate to the subpage showing the relevant contents.
- Individual page (except Football Analysis page): Uses expanders to hide section contents and allows the user to control what they want to see/read.
  - Artifacts on the left, includes GIFs/videos/PDFs, takes up about 20% of the component's width.
  - Project write-up on the right, including background/context, methods/work/research, challenges, and effects, takes up the remaining 80% of the component's width.
- Football Analysis page:
  - Video Analysis and Team & Player Analysis tabs:
    - Uses similar layout to YouTube/Twitch.
    - Artifact (GIFs or PDFs) on the left, takes up 70% of the component's width.
    - List of other projects on the right, including their titles and descriptions, takes up the remaining 30% of the component's width.
    - Choosing GIFs over normal videos because posting football-related videos anywhere will lead to a DMCA, thus nowhere can host those videos. So turning them into GIFs means they can be stored in a CDN and shows directly on the page.
  - Data Analysis page: just like the Individual page above.
  - Data Visualisation page:
    - Very lazy grid layout.
    - Showcases all visualisations of the same type above, includes a title and a short description at the bottom.
    - Originally intended to have frames to look like a museum showcase, but I thought that added too much complication and inconvenience to the user's experience.
    - Will have to think of a better way to display all of these vizzes.

**Contact page**:

- Also a grid layout, what a surprise! Inspired by layout of [Marco Cornacchia's portfolio](https://www.marco.fyi/contact).
- No forms, to avoid bot spamming. Plus I don't have a place to handle forms on the backend anyway.
- Mimics layouts of apps that I use almost everyday (Discord, Gmail, Bluesky).
- Almost acting like the Socials collapsible section on the Header, but bigger and better.

**Archive page**:

- Borrowed idea from [Natalie Almosa's portfolio](https://nataliealmosa.ca/archive).
- Shows previous iterations of my portfolio.
- Intended to showcase the thought process that led me to this current layout and design of the portfolio.

**Responsive/Mobile version**:

Somewhat similar to the layout of my v1.0 portfolio, but with newer components and design.

## Third-party sites

Yes, this portfolio fetches data from third-party sites for ~~nefarious reasons~~ displaying artifacts. No, this portfolio does not uses third-party services to mine or track anything, I'm not that evil.

Anyway, this portfolio fetches data from and for:

- [Wordpress](https://wordpress.com): static images and GIFs displayed all across this portfolio. Because I migrated from a Wordpress-based portfolio, I still want to use it as my main CDN instead of moving all contents over to AWS or a different CDN.
- [Substack](https://www.talking-tactics.com): blog contents for displaying on the blog component on the home page. Done automatically via a script, should not affect the client-side, but the browser will fetch title images and blog contents such as title, description, and publishing date.
- [YouTube](https://youtube.com): a couple of videos here and there. Serves the same purpose as the images, but uses videos for better demonstration.
- [Streamlit](https://streamlit.io): Streamlit-based apps and dashboards that were originally published on there. Because Streamlit apps can't be static web pages, and can't be deployed from GitHub, they have to be brought over from Streamlit using `iframe`. Inconvenience, but it is what it is.
- [Google Drive](https://drive.google.com): PDF files and videos that can't be posted onto YouTube (because of their demonitisation scan).
- [Google Photos](https://photos.google.com): only for some photos, especially on the Graphic Design pages. Originally I posted my own designs on there, so it's just to fetch the photos from there and display under the Scouting Handbook sections.
- [Wakelet](https://wakelet.com/@darylgouilard): for media files that I might have forgot. My original portfolio was/is hosted on Wakelet and I have migrated a lot of contents on that portfolio over to Wordpress CDN, but I might have forgot something and still importing from there instead. But Wakelet's server is very inconsistent and can lose connection at any time, so please let me know if something is not loading as intended!
