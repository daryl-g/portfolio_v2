<script lang="ts">
	// Custom component
	import OptaForum from './data-analysis/OptaForum.svelte';
	import FootballAustralia from './data-analysis/FootballAustralia.svelte';
	import OnSports from './data-analysis/OnSports.svelte';
	import BrisbaneOlympic from './data-analysis/BrisbaneOlympic.svelte';
	import MelbourneKnights from './data-analysis/MelbourneKnights.svelte';
	import BrisbaneRoar from './data-analysis/BrisbaneRoar.svelte';
	import Stenhousemuir from './data-analysis/Stenhousemuir.svelte';
</script>

<div class="many-things-i-worked-on">
	<OptaForum />
	<FootballAustralia />
	<Stenhousemuir />
	<BrisbaneRoar />
	<MelbourneKnights />
	<OnSports />
	<BrisbaneOlympic />
</div>

<style>
	/* Data analysis content styling */
	.many-things-i-worked-on {
		height: 100%;
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 1.5rem;
	}
</style>
