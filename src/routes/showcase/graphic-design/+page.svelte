<script lang="ts">
	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import SaintsVN from '#lib/components/showcase/graphic-design/SaintsVN.svelte';
	import HandbookV1 from '#lib/components/showcase/graphic-design/HandbookV1.svelte';
	import HandbookV2 from '#lib/components/showcase/graphic-design/HandbookV2.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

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
