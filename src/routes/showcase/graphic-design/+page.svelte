<script lang="ts">
	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import SaintsVN from '#lib/components/showcase/graphic-design/SaintsVN.svelte';
	import HandbookV1 from '#lib/components/showcase/graphic-design/HandbookV1.svelte';
	import HandbookV2 from '#lib/components/showcase/graphic-design/HandbookV2.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Graphic Design | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="A self-taught graphic designer with creativity and eccentricity at heart, take a look at what Daryl has designed!"
	/>
	<link rel="canonical" href="https://daryldao.com/showcase/graphic-design" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Graphic Design | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="A self-taught graphic designer with creativity and eccentricity at heart, take a look at what Daryl has designed!"
	/>
	<meta property="og:url" content="https://daryldao.com/showcase/graphic-design" />
</svelte:head>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'image'} title={'Graphic Design'} colour={'#05e0fc'} />
	<p class="intro-text">
		I am a self-taught graphic designer driven by creativity and curiosity to create eye-catching
		graphics and visualisations for my own projects.
	</p>
	<div class="still-the-content-protecting-thingy">
		<SaintsVN />
		<HandbookV2 />
		<HandbookV1 />
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		margin-inline: auto;
		overflow-y: scroll;
	}

	.intro-text {
		margin-top: 1.5rem;
		color: #fff;
		font-family: 'Open Sans', 'Inter', system-ui, sans-serif;
		font-weight: 500;
		font-size: 1.2rem;
		text-align: center;
	}

	.still-the-content-protecting-thingy {
		width: 90%;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		margin-top: 2rem;
		margin-inline: auto;
	}
</style>
