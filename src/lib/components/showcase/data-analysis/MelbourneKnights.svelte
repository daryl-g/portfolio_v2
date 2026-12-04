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

<Expander header={'Melbourne Knights FC'} bgColour={'#ee1a1a'} headerColour={'#fff'}>
	<div class="knights-contents project-contents">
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
			</ul>
		</section>
		<section class="background">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="background-header">Background</h2>
			<p>
				During the domestic 2023 season, I supported Melbourne Knights and head coach Ben Cahn, whom
				I worked under at Brisbane Olympic FC, after they qualified for the national knockout stage
				of Australia's domestic cup. I was tasked to analyse Melbourne Knights' oppositions during
				the campaign and provide insights from data to find an advantage for the team and make a
				deep run through the knockout rounds.
			</p>
		</section>
		<section class="research">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="research-header">Process</h2>
			<h3><b>Challenges</b></h3>
			<p>
				• Outside of Australia's top division (A-League), data and footage for the lower divisions
				was hard to come by, which made the analysis process slightly difficult due to the limited
				information found on opposition teams. If data were found, the very limited number of
				matches covered also provided unreliable insights due to small sample size.
				<br />
				• Below the top division, the second division and many tiers below were split by states. This
				made it harder to determine the quality of the oppositions in relation to other teams from other
				states. It was not possible to use data to judge the strengths due to the lack of cross-state
				matches that were previously played outside of the national cup.
			</p>
			<h3><b>Process</b></h3>
			<p>
				Despite the challenges faced, I still undertook the analysis of opposition teams and
				delivered reports on a timely basis. Matches that were analysed were chosen with variety,
				including opposition's matches against much stronger, similar strength, and weaker teams
				compared to Melbourne Knights, to identify behaviours and different approaches taken by the
				opposition. Team patterns were identified through repetitive patterns and behaviours spotted
				during the selected matches, then re-evaluated, confirmed, and supported through data
				visualisations. Data were also collected and visualised from the opposition's previous
				matches at the Australia Cup and local state league whereever data was available.
			</p>
		</section>
		<section class="effects">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="effects-header">Results</h2>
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
		</section>
	</div>
</Expander>

<style>
	.knights-contents {
		width: 99%;
		margin: 1rem 0;
		margin-inline: auto;
	}
</style>
