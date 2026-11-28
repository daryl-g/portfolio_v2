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
		<Divider {...mutedDivider} thickness={'3px'} />
		<h2 class="background-header">Background</h2>
		<p>
			During the domestic 2023 season, I supported Melbourne Knights and head coach Ben Cahn, whom I
			worked under at Brisbane Olympic FC, after they qualified for the national knockout stage of
			Australia's domestic cup. I was tasked to analyse Melbourne Knights' oppositions during the
			campaign and provide insights from data to find an advantage for the team and cause an upset.
		</p>
		<Divider {...mutedDivider} thickness={'3px'} />
		<h2 class="research-header">Challenges</h2>
		<p>
			What is a channel and why is it important from a data and coaching perspective? How can
			channels be differentiated from the half-spaces?
		</p>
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
	</div>
</Expander>

<style>
	.knights-contents {
		width: 99%;
		margin: 1rem 0;
		margin-inline: auto;
	}
</style>
