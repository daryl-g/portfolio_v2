<script lang="ts">
	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'image'} title={'Graphic Design'} colour={'#05e0fc'} />
	<div class="still-the-content-protecting-thingy">
		<Expander header={'Data visualisations'} bgColour={'#05e0fc'} headerColour={'#fff'}>
			<p>Blah</p>
		</Expander>
		<Expander
			header={'Southampton FC Vietnam'}
			subheader={'2022-2023'}
			bgColour={'#b81a28'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<p>Blah</p>
		</Expander>
		<Expander
			header={'Scouted Handbook v2'}
			subheader={'2019'}
			bgColour={'#2b5d30'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<p>Blah</p>
		</Expander>
		<Expander
			header={'Scouted Handbook v1'}
			subheader={'2018'}
			bgColour={'#393938'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<p>Blah</p>
		</Expander>
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 95dvh;
		min-height: 0;
		margin-top: 1rem;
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
</style>
