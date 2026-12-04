<script lang="ts">
	import favicon from '#lib/assets/favicon.jpg';

	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import SaintsVN from '#lib/components/showcase/graphic-design/SaintsVN.svelte';
	import HandbookV1 from '#lib/components/showcase/graphic-design/HandbookV1.svelte';
	import HandbookV2 from '#lib/components/showcase/graphic-design/HandbookV2.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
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
	<div class="still-the-content-protecting-thingy">
		<Expander header={'Data visualisations'} bgColour={'#0599ad'} headerColour={'#fff'}>
			<p>Coming soon!</p>
		</Expander>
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

	.still-the-content-protecting-thingy {
		width: 90%;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		margin-top: 2rem;
		margin-inline: auto;
	}

	.still-the-content-protecting-thingy p {
		color: #fff;
	}
</style>
