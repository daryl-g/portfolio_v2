<script lang="ts">
	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'computer'} title={'Softwares & Websites'} colour={'#13dbb7'} />
	<div class="still-the-content-protecting-thingy">
		<Expander
			header={'Kashy Australia'}
			subheader={'2024-present'}
			bgColour={'#d4452d'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<p>Coming soon!</p>
		</Expander>
		<Expander
			header={'BSD Robotics'}
			subheader={'2024'}
			bgColour={'#e23126'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<p>Coming soon!</p>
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

	.still-the-content-protecting-thingy p {
		color: #fff;
	}
</style>
