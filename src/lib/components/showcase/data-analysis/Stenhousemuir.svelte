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
		<Divider {...mutedDivider} thickness={'3px'} />
		<h2 class="background-header">Background</h2>
		<p>
			Throughout April 2024, I volunteered to work as a recruitment analyst for a Scottish club to
			help their recruitment team in identifying potential transfer targets for the 2024 summer
			transfer window.
		</p>
		<p>
			With the club going through a significant stage, there was the need to recruit new players
			that fit with their style of play and could help the club achieve new heights in their current
			division. I have had the opportunity to discuss with the club’s Head of Football Operations
			about their recruitment and using Wyscout data to create shortlists of potential transfer
			targets for the 2024 summer transfer window.
		</p>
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
			Using Wyscout data, I summarised the team’s style of play using relevant metrics for all three
			phases of play: in possession, out of possession, and set pieces. With the team style summary
			and a list of relevant metrics gathered through discussions with the club’s Head of Football
			Operations, I looked for players throughout the Scottish lower divisions who stood out for
			each metric group and for different positions that the club was looking for, while also
			considering the club’s available budget and values to the club.
		</p>
		<h3>Team style notes</h3>
		<p>
			<b>Formation</b>: 4-2-3-1
			<br />
			• Simple 4-2-3-1 with no particular special positions/roles
			<br />
			• Strong connections between the wide players (CB → FB → Winger)
		</p>
		<Divider {...mutedDivider} thickness={'3px'} />
		<h2 class="effects-header">Effects</h2>
		<a
			href="https://www.thenewdaily.com.au/sport/2023/09/17/melbourne-knights-brisbane-roar-australia-cup-semi-final"
			target="_blank"
			rel="noopener"
			referrerpolicy="no-referrer-when-downgrade"
		>
			<p>
				2023 Australia Cup semi-finalist, beating many top state oppositions:
				<b>Lions FC (Queensland; Round of 32)</b>,
				<b>Campbelltown City (Adelaide; Round of 16)</b>,
				<b>Heidelberg United (Victoria; Quarter-final)</b>, and only narrowly lost to top division
				opposition Brisbane Roar in the semi-final.
			</p>
		</a>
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
		height: 100%;
	}

	@media (min-width: 768px) {
		.process-artifacts {
			flex-direction: row;
			overflow-y: scroll;
		}
	}
</style>
