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

<Expander header={'VTVCab - On Sports'} bgColour={'#ec1c24'} headerColour={'#fff'}>
	<div class="on-sports-thingy project-thingies">
		<div class="on-sports-artifacts project-artifacts">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_185136.png"
				alt="My visualisation depicting Vietnam's Nguyen Quang Hai's touches at the 2024 AFF Cup being shown on VTVCab's Decoded TV show"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_185128.png"
				alt="A wider angle of the Decoded studio with my visualisation depicting Nguyen Quang Hai's touches at the 2022 AFF Cup being shown on the wide screen"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/quanghai_touches.jpg"
				alt="The original version of my visualisation depicting Nguyen Quang Hai's touches at the 2022 AFF Cup"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184858.png"
				alt="My visualisation depicting Barcelona's Dani Alves's touches against Atletico Madrid in the 2021/22 La Liga season being shown on VTVCab's Decoded TV show"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184849.png"
				alt="A wider angle of the Decoded studio with my visualisation depicting Barcelona's Dani Alves's touches against Atletico Madrid in the 2021/22 La Liga season being shown on the wide screen"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/danialves_touches.png"
				alt="The original version of my visualisation depicting Barcelona's Dani Alves's touches against Atletico Madrid in the 2021/22 La Liga season"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184817.png"
				alt="My visualisation depicting Barcelona's passing network against Atletico Madrid in the 2021/22 La Liga season being shown on VTVCab's Decoded TV show"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184755.png"
				alt="A wider angle of the Decoded studio with my visualisation depicting Barcelona's passing network against Atletico Madrid in the 2021/22 La Liga season being shown on the wide screen"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/barcelona_passing_network.png"
				alt="The original version of my visualisation depicting Barcelona's passing network against Atletico Madrid in the 2021/22 La Liga season"
			/>
		</div>
		<div class="on-sports-contents project-contents"></div>
	</div>
</Expander>
