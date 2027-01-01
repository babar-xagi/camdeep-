<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type Resource = {
		slug: string;
		title: string;
		description: string;
		resource_type_label: string;
		author: string | null;
	};

	let items = $state<Resource[]>([]);
	let error = $state('');

	onMount(async () => {
		try {
			const data = await apiGet<{ items: Resource[] }>('/resources');
			items = data.items;
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load resources.';
		}
	});
</script>

<section class="mx-auto max-w-6xl px-4 py-16">
	<h1 class="text-5xl">Learning resources</h1>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-2">
		{#each items as item}
			<a href={`/resources/${item.slug}`} class="rounded-2xl border border-navy/10 bg-white p-6">
				<p class="text-sm font-semibold text-blue">{item.resource_type_label}</p>
				<h2 class="mt-2 text-2xl">{item.title}</h2>
				<p class="mt-3 text-navy/70">{item.description}</p>
			</a>
		{/each}
	</div>
</section>
