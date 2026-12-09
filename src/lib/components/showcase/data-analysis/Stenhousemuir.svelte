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

<Expander header={'Stenhousemuir FC'} bgColour={'#650e11'} headerColour={'#f69325'}>
	<div class="stenhousemuir-contents project-contents">
		<section class="collaborators">
			<h2 class="collaborators-header">Team</h2>
			<ul class="collaborators-list">
				<li>
					<a
						href="https://www.linkedin.com/in/martin-christie-3024369/"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• Martin Christie, Director of Football
					</a>
				</li>
			</ul>
		</section>
		<section class="background">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="background-header">Background</h2>
			<p>
				Throughout April 2024, I volunteered to work as a recruitment analyst for a Scottish club to
				help their recruitment team in identifying potential transfer targets for the 2024 summer
				transfer window.
			</p>
			<p>
				With the club going through a significant stage, there was the need to recruit new players
				that fit with their style of play and could help the club achieve new heights in their
				current division. I have had the opportunity to discuss with the club’s Head of Football
				Operations about their recruitment and using Wyscout data to create shortlists of potential
				transfer targets for the 2024 summer transfer window.
			</p>
		</section>
		<section class="research">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="research-header">Process</h2>
			<div class="process-artifacts">
				<img
					src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-25_160927093.png"
					alt="A summary of Stenhousemuir's team style analysed using data"
				/>
				<img
					src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-25_160919072.png"
					alt="An example player dashboard for one of the players in the shortlist"
				/>
			</div>
			<p>
				Without prior knowledge of Stenhousemuir's style of play and the short turnover period of
				the project, I used Wyscout's data and clips to get an overview of the team's playing style,
				including all three phases of play: in possession, out of possession, and set pieces, and
				identify criterias for assessing and identifying players. I also utilised data to analyse
				attributes and traits of the club's existing players to find areas of improvement for
				players that will be included on the shortlist.
			</p>
			<p>
				With the playing style summary and a list of relevant metrics gathered through discussions
				with the club’s Director of Football, I scouted and filtered for players who played in the
				bottom three Scottish professional tiers and also stood out for each metric group and for
				different positions that the club was recruiting, while also considering the club’s
				available budget and adaptability to the club's culture and dressing room.
			</p>
		</section>
		<section class="effects">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="effects-header">Effects</h2>
			<p>
				From the project, I was able to identify many players who performed well throughout the past
				two seasons of Scottish football and sent my recommendations to the club’s Director of
				Football for their recruitment drive ahead of the 2024 season. Many of the recommended
				players were further internally considered by the Director of Football and the club's
				recruitment team after the project concluded.
			</p>
			<a
				href="https://www.falkirkherald.co.uk/sport/football/stenhousemuir-secure-spot-in-scottish-championship-next-season-8549917"
				target="_blank"
				rel="noopener"
				referrerpolicy="no-referrer-when-downgrade"
			>
				<p>
					Since the 2024 season when I worked with the club, Stenhousemuir have also achieved two
					consecutive promotions to rise from the Scottish League Two (4th tier) to the Scottish
					Championship (2nd tier). They have also made multiple cup runs over the past couple of
					seasons, causing upsets along the way.
				</p>
			</a>
		</section>
	</div>
</Expander>

<style>
	.stenhousemuir-contents {
		width: 99%;
		margin: 1rem 0;
		margin-inline: auto;
	}

	.process-artifacts {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	.process-artifacts img {
		width: auto;
		height: auto;
		object-fit: contain;
	}

	@media (min-width: 768px) {
		.process-artifacts {
			flex-direction: row;
			overflow-y: scroll;
		}
	}
</style>
