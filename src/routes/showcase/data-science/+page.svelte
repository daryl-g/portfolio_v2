<script lang="ts">
	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import EntainANZ from '#lib/components/showcase/data-science/EntainANZ.svelte';
	import QUT from '#lib/components/showcase/data-science/QUT.svelte';
	import ALeagueApp from '#lib/components/showcase/data-science/ALeagueApp.svelte';
	import OlympicFCApp from '#lib/components/showcase/data-science/OlympicFCApp.svelte';
	import VietnamNTApp from '#lib/components/showcase/data-science/VietnamNTApp.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Data Science | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Exploring data and harness insights from numbers have driven Daryl's career as a data scientist while also branching out to be a data engineer and data analyst."
	/>
	<link rel="canonical" href="https://daryldao.com/showcase/data-science" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Data Science | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Exploring data and harness insights from numbers have driven Daryl's career as a data scientist while also branching out to be a data engineer and data analyst."
	/>
	<meta property="og:url" content="https://daryldao.com/showcase/data-science" />
</svelte:head>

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
