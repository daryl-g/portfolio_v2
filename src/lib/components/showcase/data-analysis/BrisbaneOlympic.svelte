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

	// Custom component
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<Expander header={'Brisbane Olympic FC'} bgColour={'#b20f0f'} headerColour={'#fff'}>
	<div class="olympicfc-thingy project-thingies">
		<section class="olympicfc-artifacts project-artifacts">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/screenshot-2024-12-25-101920.png"
				alt="Home screen for Olympic FC's data dashboard, with instructions and notes on missing matches"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/screenshot-2024-12-25-101950.png"
				alt="Team performance screen for Olympic's data dashboard with options to create a radar chart"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/screenshot-2024-12-25-102026.png"
				alt="Also on the team performance screen, now with options to create scatter plots and other visualisations"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/screenshot-2024-12-25-102136.png"
				alt="A scatter plot created on the team performance screen, highlighting teams' efficiency in retaining possession"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/screenshot-2024-12-25-102216.png"
				alt="Post-match analysis screen for Olympic's data dashboard, with different visualisation options and dropdown to pick different past matches"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/screenshot-2024-12-25-102237.png"
				alt="Opposition analysis screen for Olympic's data dashboard, with different visualisation options and dropdown to pick different past matches. Have worked with previous schedule, now throwing an error due to no upcoming match"
			/>
		</section>
		<div class="olympicfc-contents project-contents">
			<section class="collaborators">
				<h2 class="collaborators-header">Team</h2>
				<ul class="collaborators-list">
					<li>
						<a
							href="https://www.linkedin.com/in/ben-cahn-89b4a655/"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							• Ben Cahn, Head Coach
						</a>
					</li>
					<li><p>• Nathan Muir, Assistant Coach & Head Analyst (2020 - 2021)</p></li>
					<li>
						<a
							href="https://www.linkedin.com/in/richard-greer-17050238/"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							• Richard Greer, Assistant Coach (2021 - 2022)
						</a>
					</li>
					<li>
						<a
							href="https://www.linkedin.com/in/thibault-berthier-b65482153/"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							• Thibaut Gerthier, Media Manager
						</a>
					</li>
				</ul>
			</section>
			<section class="background">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="background-header">Background</h2>
				<p>
					In 2020, I was offered the opportunity to join Australia-based semi-professional club
					Brisbane Olympic FC as a performance analyst. It was my first experience working with a
					football club after three years as a freelance football writer, but the club gave me the
					space to learn about the workflow of a football team and improve as an analyst.
				</p>
				<p>
					Working directly with then-assistant coach Nathan Muir and then-head coach Ben Cahn, I was
					tasked to compile weekly reports about the team's upcoming oppositions using videos and
					data. Furthermore, the coaching staff was very open to using data as part of their weekly
					workflow and I was encouraged to bring new data-related ideas to implement.
				</p>
			</section>
			<section class="research">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="research-header">Challenges & Solutions</h2>
				<p>
					Because this was my first experience working with a football club, I took the initiative
					to learn from other analysts in the industry through conference talks and public
					tutorials. I also learned from constant and iterative feedback given by members of the
					coaching staff to deliver precise information in a timely manner. I was also fortunate to
					join during a season that was interrupted by a global pandemic, which gave me more time to
					deepen my knowledge and improve my analysis skills.
				</p>
				<p>
					Prior to working with Olympic FC, I was a freelance football writer with a focus on
					analysis articles. The audience group that I served was looking for lengthy-written
					articles with static images to support what I wrote. However, during my time working with
					Olympic's coaching staff, I learned that football coaches require information to be short,
					but clearly formatted along with telestrated videos to highlight repeated patterns from
					teams and players. Through constant feedback from the coaching staff, I changed my weekly
					reports to adapt to the coaching staff's needs and learned how to telestrate clips to
					deliver the insights that I managed to spot.
				</p>
				<p>
					My time with Olympic FC also aligned with my progress to earn a Bachelor's in Computer &
					Data Science, which was a challenge in itself to balance my study and working time without
					falling behind on both. Over time, I used the knowledge earned from my degree to introduce
					and build many data-focused solutions to assist the coaching staff's workflow. Since the
					coaching staff was also fairly new to data visualisations and tools, I took the initiative
					to introduce and explain how to use and interpret such visualisations and tools and how
					they could use to improve their analysis.
				</p>
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="research-header">Deliverables</h2>
				<p>
					Along with weekly opposition reports, I also delivered an internal, web-based data
					dashboard to the coaching staff built using Python, Matplotlib, and Streamlit. The
					dashboard was built upon knowledge I gathered from clubs who were pioneers in football
					analytics and based on Vosse de Boode's philosophy of giving coaches and players more
					control and access to their data.
				</p>
				<p>
					The dashboard contained:
					<br />
					• Overview team & league data, for performance analysis and comparison,
					<br />
					• Past matches' data, for post-match reviews by coaches and players,
					<br />
					• Next opposition's performance & match data, for opposition analysis and preparation,
					<br />
					• Automatic schedule update and data collection.
				</p>
				<p>
					The aim of the dashboard was to automate my data visualisation process and gave me more
					time to analyse matches and telestrate clips. The dashboard was also used to direct
					questions from coaches and players regarding data to a platform where they could find
					answers in their own time instead of having to wait for a response from me, while also
					encouraged coaches and players to learn more about data and make deeper questions about
					their performance and habits on the pitch.
				</p>
				<p>
					The dashboard was not without its weaknesses, however, which was due to my lack of
					experience at the time.
					<br />
					• It lacked a proper error logging notification system and I was only notified of errors from
					coaches using the dashboard.
					<br />
					• It was also made with a non-Streamlit-supported multipage function, which was only officially
					introduced in June 2022, thus sometimes did not work properly.
					<br />
					• The layout design of the dashboard was also made without user experience in mind and led to
					minor frustrations when using the app and viewing visualisations.
					<br />
					• All visualisations created with the app were static visualisations made with Matplotlib, which
					did not allow for further exploration of the data.
					<br />
					<i>
						Side note: All problems above were addressed in a future (2025) Streamlit-based
						<a
							href="https://alw-recruitment-dashboard.streamlit.app"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							<u>project</u>
						</a>
						about building a recruitment dashboard for A-League Women teams.
					</i>
				</p>
			</section>
			<section class="effects">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="effects-header">Achievements</h2>
				<p>
					<a
						href="https://en.wikipedia.org/wiki/2020_in_Queensland_soccer#2020_National_Premier_Leagues_Queensland"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• 2020 NPL Queensland league runners-up
					</a>
					<br />
					<a
						href="https://en.wikipedia.org/wiki/2020_in_Queensland_soccer#Finals"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• 2020 NPL Queensland finals runners-up
					</a>
					<br />
					<a
						href="https://en.wikipedia.org/wiki/2021_in_Queensland_soccer#2021_National_Premier_Leagues_Queensland"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• 2021 NPL Queensland league third-placed
					</a>
					<br />
					<a
						href="https://en.wikipedia.org/wiki/2021_in_Queensland_soccer#Finals"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• 2021 NPL Queensland finals runners-up
					</a>
					<br />
					<a
						href="https://en.wikipedia.org/wiki/2022_in_Queensland_soccer#2022_National_Premier_Leagues_Queensland"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• 2022 NPL Queensland league fourth-placed
					</a>
					<br />
					<a
						href="https://en.wikipedia.org/wiki/2022_in_Queensland_soccer#Finals"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• 2022 NPL Queensland finals runners-up
					</a>
				</p>
			</section>
		</div>
	</div>
</Expander>
