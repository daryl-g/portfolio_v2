<script lang="ts">
	const mutedDivider: {
		startColor: string;
		middleColor: string;
		endColor: string;
	} = {
		startColor: '#c0c0c01a',
		middleColor: '#c0c0c01a',
		endColor: '#c0c0c01a'
	};

	// Custom components
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<Expander
	header={'Vietnam National Team Data App'}
	subheader={'2021'}
	bgColour={'#cb2028'}
	headerColour={'#fff'}
	subheaderColour={'#c0c0c0'}
>
	<div class="vietnam-app-contents many-things-i-worked-on">
		<section class="background">
			<h2 class="background-header">Background</h2>
			<p>
				Between 2020 and 2022, when Vietnam men’s national team qualified for the third round of the
				World Cup Asian Qualifiers, I wanted to build a dashboard that could highlight that historic
				achievement of the team. Having been inspired by Football Manager’s latest feature, the Data
				Hub, I searched to find Python packages and libraries that could help me build a dashboard,
				and I came across Streamlit, which is where the dashboard is still being hosted to this day.
			</p>
			<p>
				In 2025, having come off of the week-long 2025 Snowflake Discover event feeling inspired
				with new ideas, I also found myself unable to resist the urge to get back into creating
				Streamlit dashboard having seen the great work that
				<a
					href="https://bengriffis.com/"
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					Ben Griffis
				</a>
				has done with his Scouting App. Combining the feeling of being inspired, an irresistible urge,
				a Snowflake trial account, and a 3-year-old Streamlit dashboard, and I had a new idea for myself
				to work on during February of 2025, and that was integrating the Vietnam National Team data dashboard
				into Snowflake!
			</p>
		</section>
		<Divider {...mutedDivider} thickness={'2px'} />
		<section class="site-within-a-site">
			<!-- <iframe
				src="https://vietnam-nt-data-app.streamlit.app/?embed=true&embed_options=dark_theme&embed_options=show_padding&embed_options=hide_loading_screen"
				title="A-League Women Recruitment Dashboard"
				style="height: 100%; width: 100%;"
				allow="clipboard-read;clipboard-write;"
				loading="lazy"
			></iframe> -->
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003235892.png"
				alt="The home page of the Vietnam national team dashboard, hosted on Streamlit"
			/>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003343813.png"
				alt="The player aggregated data screen with available options for competitions, positions, visualisations on display, and touch map options to display"
			/>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003416779.png"
				alt="Nguyễn Quang Hải's cross map from the third round of the 2022 World Cup Asian Qualifiers generated from the player performance tab"
			/>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003515563.png"
				alt="Nguyễn Công Phượng's shots map from the third round of the 2022 World Cup Asian Qualifiers generated from the player performance tab"
			/>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003608371.png"
				alt="The player performance screen for player data from different competitions of the dashboard"
			/>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003714695.png"
				alt="The match analysis screen with available options and buttons of the dashboard"
			/>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003750204.png"
				alt="A passing network of Vietnam against China created using the data dashboard"
			/>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_003816598.png"
				alt="A passing network of Japan against Vietnam created using the data dashboard"
			/>
		</section>
		<section class="research">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="research-header">Technicalities</h2>
			<p>
				After talking with people who have worked in football and through my experience as a data
				scientist, I realised the need for an automated pipeline to help saving time for coaches and
				key decision-makers, which will allow them to focus on different projects and tasks. As
				such, the initial idea for this project was to establish and mimic an actual pipeline going
				from raw Opta data to a completed Streamlit dashboard that uses cleaned-up data to create
				visualisations.
			</p>
			<div class="project-thingies">
				<img
					src="https://dgouilard5.wordpress.com/wp-content/uploads/2025/02/image_2025-02-28_154235202.png"
					alt="Proposed pipeline for the project of integrating the dashboard into Snowflake"
				/>
			</div>
			<p>
				The main advantages of having a Streamlit app hosted in Snowflake, compared to hosting the
				same app on Streamlit Cloud, are:
				<br />
				• Accessing structured, cleaned data that have been injected into Snowflake, instead of packaging
				unstructured or semi-structured data with the app.
				<br />
				• Ease of access to the injected data thanks to Snowflake’s seamless integration into Visual Studio
				Code.
				<br />
				• Ability to manage access from within an organisation through Snowflake’s permission levels,
				instead of sharing links and having unwanted people accessing the app.
				<br />
				These advantages are obviously more targeted to football clubs or organisations where the need
				for private dashboard is more prevalent compared to the public football analytics community. As
				such, the use case for Snowflake here is creating multiple dashboards that serve different purposes
				and access the same database, but use different data from different schemas/tables. With the original
				dashboard, Streamlit Cloud was sufficient for the job.
			</p>
			<p>
				The process of deploying the dashboard from my Github Codespace onto Snowflake was made a
				lot easier thanks to Snowflake’s extension on Visual Studio Code. Furthermore, all scripts
				used for the dashboard are stored, hosted, and made available through my GitHub repository.
				Snowflake also assisted in creating app packages for the app, which can then be distributed
				to relevant users from within an organisation for them to install the app on their Snowflake
				account and use the app.
			</p>
			<p>
				Even though the front-end of both apps do not look too different to each other, the back-end
				has changed quite significantly. With more programming experience under my belt, I went back
				to the original code and did a lot of refactoring to make the code more readable and less of
				a mess, which includes copying repeatable sections of code into multiple functions that can
				be used, creating more utility functions for smaller, repeated tasks, and reorganising the
				structure of the repository.
			</p>
			<p>
				Another challenge that I experienced was the inability to inject Opta events data into
				Snowflake due to the complexity of the files. I entered this project with no clear database
				plan for the schema and tables that I wanted to create, and had to resort to creating tables
				on the fly based on the info given in the JSON files. This severely limited Snowflake’s
				ability of handling Opta data, and the raw JSON files had to be packaged along with the app
				in order for it to create visualisations.
			</p>
		</section>
		<section class="effects">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="effects-header">Aftermath</h2>
			<p>
				The project was definitely a learning curve for me, especially when it came to handling and
				establishing that connection between Snowflake and my existing dashboard. I only knew
				Snowflake as a data warehousing platform, but the Snowflake Discover event taught me that it
				has more capabilities than I first thought. While this project utilised some more features,
				I felt that I did not utilise most of what Snowflake can do due to the limited time that I
				had to prepare this. But, in the end, it was still an enjoyable challenge and I came away
				learning a whole lot.
			</p>
			<p>
				Lastly, because the dashboard was hosted on my personal Snowflake account, it unfortunately
				went away after my trial account finishes. That is the reason why I recorded the demo video
				as an artifact, but this dashboard is not too different to the previous dashboard that I
				made anyway.
			</p>
			<div class="actually-showcasing-the-thing">
				<iframe
					width="560"
					height="315"
					src="https://www.youtube.com/embed/PJHoGb-A-f0?si=jmsHoSESAa9kD-Ry"
					title="Vietnam national team dashboard in Snowflake demo"
					frameborder="0"
					allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
					referrerpolicy="strict-origin-when-cross-origin"
					allowfullscreen
				></iframe>
			</div>
		</section>
	</div>
</Expander>

<style>
	.vietnam-app-contents {
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	.vietnam-app-contents a {
		text-decoration: underline;
	}

	.site-within-a-site {
		width: 100%;
		display: flex;
		flex-direction: row;
		gap: 0.5rem;
		overflow-y: scroll;
	}

	.site-within-a-site img {
		width: auto;
		height: auto;
		object-fit: contain;
		border-radius: 20px;
	}

	.project-thingies,
	.actually-showcasing-the-thing {
		width: 100%;
		display: flex;
		flex-direction: row;
		justify-content: center;
	}

	.project-thingies img {
		border-radius: 20px;
	}
</style>
