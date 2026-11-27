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
		<div class="olympicfc-artifacts project-artifacts">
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
		</div>
		<div class="olympicfc-contents project-contents">
			<h2 class="background-header">Background</h2>
			<p>
				In 2024, I was offered the opportunity to assist Football Australia's Data & Insights
				department during a transition period and in the run-up to the 2026 AFC Women's Asian Cup
				and 2026 FIFA World Cup. As one of the first on-board members of the department, I was
				tasked to assess and migrate existing in-house tools and projects while introducing new
				ideas to help the department catch up with the rest of football analytics industry.
			</p>
			<Divider {...mutedDivider} thickness={'3px'} />
		</div>
	</div>
</Expander>
