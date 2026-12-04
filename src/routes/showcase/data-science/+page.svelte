<script lang="ts">
	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import EntainANZ from '#lib/components/showcase/data-science/EntainANZ.svelte';
	import QUT from '#lib/components/showcase/data-science/QUT.svelte';
	import ALeagueApp from '#lib/components/showcase/data-science/ALeagueApp.svelte';
	import OlympicFCApp from '#lib/components/showcase/data-science/OlympicFCApp.svelte';
	import VietnamNTApp from '#lib/components/showcase/data-science/VietnamNTApp.svelte';
</script>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'bar_chart'} title={'Data Science'} colour={'#ea7600'} />
	<div class="still-the-content-protecting-thingy">
		<h1>Work</h1>
		<EntainANZ />
		<QUT />
		<h1>Projects</h1>
		<ALeagueApp />
		<OlympicFCApp />
		<VietnamNTApp />
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 95dvh;
		min-height: 0;
		margin-inline: auto;
	}

	.still-the-content-protecting-thingy {
		width: 90%;
		min-height: 0;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		margin-top: 2rem;
		margin-inline: auto;
	}

	.still-the-content-protecting-thingy h1 {
		width: fit-content;
		color: #0a002b;
		background-color: #ea7600;
		padding: 0.4rem 0.8rem;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 700;
		font-size: 1.3rem;
		border-radius: 20px;
	}

	:global(.site-within-a-site) {
		width: 100%;
		height: 60dvh;
	}
</style>
