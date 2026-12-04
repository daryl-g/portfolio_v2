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

<Expander header={'Entain Australia & New Zealand'} bgColour={'#8545dc'} headerColour={'#fff'}>
	<p>Coming soon!</p>
</Expander>
