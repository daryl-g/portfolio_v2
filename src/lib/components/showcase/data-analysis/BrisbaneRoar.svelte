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

<Expander header={'Brisbane Roar FC'} bgColour={'#ff6000'} headerColour={'#fff'}>
	<div class="roar-contents project-contents">
		<h2 class="collaborators-header">Team</h2>
		<ul class="collaborators-list">
			<li>
				<a
					href="https://www.linkedin.com/in/zachary-m-anderson/"
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					• Zac Anderson, Chief Operating Officer
				</a>
			</li>
		</ul>
		<Divider {...mutedDivider} thickness={'3px'} />
		<h2 class="background-header">Background</h2>
		<p>
			Ahead of the 2023 January transfer window, I was approached by Brisbane Roar to assist with
			finding recruitment targets
		</p>
		<Divider {...mutedDivider} thickness={'3px'} />
		<h2 class="research-header">Process</h2>
		<h3><b>Challenges</b></h3>
		<p>
			• Outside of Australia's top division (A-League), data and footage for the lower divisions was
			hard to come by, which made the analysis process slightly difficult due to the limited
			information found on opposition teams. If data were found, the very limited number of matches
			covered also provided unreliable insights due to small sample size.
			<br />
			• Below the top division, the second division and many tiers below were split by states. This made
			it harder to determine the quality of the oppositions in relation to other teams from other states.
			It was not possible to use data to judge the strengths due to the lack of cross-state matches that
			were previously played outside of the national cup.
		</p>
		<h3><b>Process</b></h3>
		<p>
			Despite the challenges faced, I still undertook the analysis of opposition teams and delivered
			reports on a timely basis. Matches that were analysed were chosen with variety, including
			opposition's matches against much stronger, similar strength, and weaker teams compared to
			Melbourne Knights, to identify behaviours and different approaches taken by the opposition.
			Team patterns were identified through repetitive patterns and behaviours spotted during the
			selected matches, then re-evaluated, confirmed, and supported through data visualisations.
			Data were also collected and visualised from the opposition's previous matches at the
			Australia Cup and local state league whereever data was available.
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
	.roar-contents {
		width: 99%;
		margin: 1rem 0;
		margin-inline: auto;
	}
</style>
