<script lang="ts">
	// A replica of the VideoPlayer but is replaced with an iframe
	// to show the PDF file instead

	// Active image
	let activePDF: {
		src: string;
		title: string;
		desc: string;
	} = $state(pdfs[0]);

	// Loading component
	let isLoading: boolean = $state(false);

	function selectPDF(pdf: (typeof pdfs)[number]) {
		isLoading = true;

		try {
			activePDF = pdf;
		} finally {
			isLoading = false;
		}
	}

	// List of analysis PDFs
	import pdfs from '#lib/data/pdf_analysis.json';

	// Custom component
	import Divider from '#lib/components/Divider.svelte';
</script>

<div class="a-projector-that-works-forever">
	<section class="static-images-thingy">
		{#if activePDF !== null}
			<iframe
				src={activePDF.src}
				title={activePDF.title}
				loading="lazy"
				allow="fullscreen"
				onload={() => (isLoading = false)}
			></iframe>
		{/if}

		{#if isLoading}
			<p class="uhh-disassociation" role="status">Loading PDF...</p>
		{/if}

		<div class="text-of-the-static-images-thingy">
			<h3>{activePDF.title}</h3>
			<p>{activePDF.desc}</p>
		</div>
	</section>
	<section class="so-many-static-images-thingy">
		{#each pdfs as file}
			{#if file.src !== activePDF.src}
				<div class="a-single-static-images-thingy">
					<button
						type="button"
						class="pressing-the-static-images-thingy"
						disabled={isLoading}
						onclick={() => {
							selectPDF(file);
						}}
					>
						<div class="text-of-the-suggested-static-images-thingy">
							<h3>{file.title}</h3>
							<p>{file.desc}</p>
						</div>
					</button>
				</div>
				<Divider
					startColor={'#c0c0c01a'}
					middleColor={'#c0c0c01a'}
					endColor={'#c0c0c01a'}
					thickness={'2px'}
				/>
			{/if}
		{/each}
	</section>
</div>

<style>
	.a-projector-that-works-forever {
		display: flex;
		flex: 1;
		flex-direction: column;
		min-height: 0;
		gap: 0.5rem;
	}

	.static-images-thingy {
		position: relative;
	}

	.static-images-thingy iframe {
		display: block;
		width: 100%;
		height: 67dvh;
		border: 0;
	}

	.uhh-disassociation {
		position: absolute;
		inset: 0;
		z-index: 1;
		display: grid;
		place-items: center;
		margin: 0;
		color: white;
		background: #00000080;
		border-radius: 20px;
	}

	.text-of-the-static-images-thingy {
		position: static;
		margin: 0 0.5rem 0.5rem;
		padding: 0.5rem;
		background: #0a002bbf;
	}

	.so-many-static-images-thingy {
		display: flex;
		flex-direction: column;
		flex: 1 1 auto;
		min-height: 0;
		gap: 1rem;
		margin: 1rem 0;
		overflow-y: auto;
	}

	.pressing-the-static-images-thingy {
		width: 100%;
		padding: 0;
		color: inherit;
		text-align: left;
		border: 0;
		cursor: pointer;
	}

	.a-single-static-images-thingy {
		display: flex;
		flex-direction: row;
		gap: 1rem;
	}

	.text-of-the-suggested-static-images-thingy h3,
	.text-of-the-static-images-thingy h3 {
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 700;
		font-size: 1.1rem;
		margin-bottom: 0.5rem;
	}

	.text-of-the-suggested-static-images-thingy h3 {
		color: #f7768e;
	}

	.text-of-the-static-images-thingy h3 {
		color: #00ffd2;
	}

	.text-of-the-suggested-static-images-thingy p,
	.text-of-the-static-images-thingy p {
		color: #fff;
		font-family: 'Open Sans', system-ui, sans-serif;
		font-weight: 500;
		font-size: 0.8rem;
	}

	@media (max-width: 480px) {
		.a-projector-that-works-forever {
			height: 100%;
		}
	}

	@media (min-width: 1024px) {
		.a-projector-that-works-forever {
			flex-direction: row;
		}

		.static-images-thingy {
			width: 70%;
			overflow-y: scroll;
		}

		.static-images-thingy iframe {
			padding: 1rem;
		}

		.so-many-static-images-thingy {
			width: 30%;
		}

		.text-of-the-suggested-static-images-thingy h3 {
			font-size: 1.3rem;
		}

		.text-of-the-static-images-thingy h3 {
			font-size: 1.5rem;
		}

		.text-of-the-suggested-static-images-thingy p {
			font-size: 0.9rem;
		}

		.text-of-the-static-images-thingy p {
			font-size: 1rem;
		}
	}

	@media (min-width: 1280px) {
		.text-of-the-static-images-thingy {
			position: absolute;
			inset: auto 0.5rem 0;
			z-index: 2;
			margin: 0;
			padding: 0;
			opacity: 0;
			visibility: hidden;
			transition:
				opacity 180ms ease,
				visibility 0s linear 180ms;
		}

		.static-images-thingy:hover .text-of-the-static-images-thingy,
		.static-images-thingy:focus-within .text-of-the-static-images-thingy {
			opacity: 1;
			visibility: visible;
			transition:
				opacity 180ms ease,
				visibility 0s;
		}
	}
</style>
